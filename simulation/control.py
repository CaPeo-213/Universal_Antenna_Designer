"""Control Center 1.9.4. CST objects are only used by their owning thread."""
import json, math, os, re, time
from datetime import datetime
from dataclasses import asdict,dataclass
from pathlib import Path
from uuid import uuid4
from simulation.acceleration import session_gpu_code
from simulation.resources import guard
from core.model_contract import validate_record,validate_history

SOLVERS={'keep':'Giữ solver của dự án','td':'HF Time Domain','fd':'HF Frequency Domain',
         'ie':'HF Integral Equation','eigen':'HF Eigenmode','asym':'HF Asymptotic'}
DEVICES={'keep':'Giữ cấu hình CST','cpu':'CPU','gpu':'GPU • Time Domain'}


@dataclass(frozen=True)
class Profile:
    solver:str='keep'
    device:str='keep'
    gpu_count:int=1
    threads:int=0
    fallback:bool=False
    override:bool=False
    low:float=3.6
    high:float=4.0
    min_ram:float=2.
    min_vram:float=2.

    def check(self):
        if self.solver not in SOLVERS or self.device not in DEVICES:
            raise ValueError('Solver hoặc thiết bị không hợp lệ.')
        if any(type(v)!=int for v in (self.threads,self.gpu_count)) or not 0<=self.threads<=1024 or not 1<=self.gpu_count<=16:
            raise ValueError('Số luồng hoặc GPU không hợp lệ.')
        if any(type(v)!=bool for v in (self.fallback,self.override)) or any(
                type(v) not in (float,int) or not math.isfinite(v) or not 0<=v<=10000
                for v in (self.low,self.high,self.min_ram,self.min_vram)):
            raise ValueError('Kiểm tra cấu hình mô phỏng.')
        if self.override and not 0<self.low<self.high:
            raise ValueError('Cần 0 < Fmin < Fmax.')
        if self.threads>(os.cpu_count() or 1024):
            raise ValueError('Số luồng vượt CPU của máy hiện tại.')
        return self

    def save(self,path):
        write(path,dict(format='uad-control-190',profile=asdict(self.check())))

    @classmethod
    def load(cls,path):
        data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        if data.get('format')!='uad-control-190':
            raise ValueError('Chọn cấu hình Simulation Control Center.')
        return cls(**data['profile']).check()


def write(path,data):
    p=Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+'.tmp')
    tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False,allow_nan=False),encoding='utf8')
    tmp.replace(p)


def build(path):
    """Only regenerate recognized UAD designs. Never import raw macro text."""
    from cst_engine.pdf_generation import BuildPlan
    from antennas.arrays import output,feed
    from antennas import mimo
    from antennas.dual import Dual
    from simulation import microstrip_io
    from simulation.rf_circuit import Ladder
    from simulation.coupler import Circuit
    from simulation.divider import Divider
    raw=validate_record(json.loads(Path(path).read_text(encoding='utf-8-sig')))
    kind=raw.get('format')
    if kind=='uad-array-1':
        job=output.project(*output.load(path))
    elif kind=='uad-feed-184':
        job=feed.plan(*feed.load(path))
    elif kind==mimo.FORMAT:
        job=mimo.load(path).plan()
    elif kind=='uad-ms-1':
        board=microstrip_io.load(path)
        code='\n'.join(microstrip_io.macro(board).splitlines()[1:-1])
        job=BuildPlan(raw,[('Microstrip',code)],1,0,False)
    elif kind in ('dual182','uad-rf-187','uad-coupler-186','uad-wilkinson-185'):
        cls={'dual182':Dual,'uad-rf-187':Ladder,'uad-coupler-186':Circuit,'uad-wilkinson-185':Divider}[kind]
        job=cls(**raw['design']).plan()
    elif raw.get('antenna_type'):
        from simulation.setup import model_history,plan
        from farfield.engine import Plan
        antenna=raw['antenna_type']
        d,geometry=model_history(antenna,raw['parameters'])
        f=d['frequency_ghz']
        setup=Plan(plan(antenna,d,.8*f,1.2*f),'')
        steps=geometry if isinstance(geometry,list) else [('Antenna',geometry)]
        job=BuildPlan(raw,steps+setup.blocks(),1,0,False)
    else:
        raise ValueError('JSON chưa hỗ trợ. Dựng bằng trình thiết kế rồi chọn dự án CST đã lưu.')
    if 'port_setup_192' in raw:
        from simulation.ports import Setup,rebuild
        job=rebuild(job,Setup.settings(raw['port_setup_192']))
    describe(job)
    return job


def describe(job):
    code='\n'.join(body for _,body in validate_history(job.steps))
    ports=[int(x) for x in re.findall(r'\.PortNumber\s+"(\d+)"',code,re.I)]
    if not ports and 'With FloquetPort' in code:
        ports=list(range(1,code.count('With FloquetPort')+1))
    if not ports or sorted(ports)!=list(range(1,len(ports)+1)):
        raise ValueError('Thiếu cổng, trùng số hoặc cổng không liên tiếp.')
    bands=re.findall(r'Solver\.FrequencyRange\s+"([^"]+)",\s*"([^"]+)"',code,re.I)
    if not bands or not 0<float(bands[-1][0])<float(bands[-1][1])<math.inf:
        raise ValueError('Thiếu dải tần hợp lệ.')
    mats=sorted(set(re.findall(r'\.Material\s+"([^"]+)"',code,re.I)))
    if not mats or re.search(r'\.Material\s+""',code):
        raise ValueError('Thiếu vật liệu.')
    for part in re.findall(r'With (?:DiscretePort|LumpedElement)\b(.*?)End With',code,re.S|re.I):
        ends=re.findall(r'\.SetP[12]\s+"False",([^\n]+)',part,re.I)
        if len(ends)==2 and ends[0].strip()==ends[1].strip():
            raise ValueError('Hai đầu cổng hoặc linh kiện trùng nhau.')
    return dict(ports=len(ports),GHz=list(map(float,bands[-1])),materials=mats,
                balun_tabs=len(getattr(job,'balun_rows',[])),history=len(job.steps),
                format=job.record.get('format',job.record.get('antenna_type','UAD')))


def model(project):
    m=getattr(project,'model3d',None)
    return m if m is not None else getattr(project,'modeler',None)


def probe(objects,methods):
    for obj in objects:
        for name in methods:
            try:
                item=getattr(obj,name)
                value=item() if callable(item) else item
                if isinstance(value,(bool,int,str,float,list,tuple,dict)):
                    return value
            except Exception:
                continue


def inspect_project(project):
    m=model(project)
    objs=[m,project]
    info={k:probe(objs,names) for k,names in {
        'solver':['get_solver_type','solver_type'],'running':['is_solver_running','is_running'],
        'parameters':['get_parameters','get_parameter_names'],'ports':['get_number_of_ports','get_ports'],
        'materials':['get_material_names','get_materials'],'GHz':['get_frequency_range'],
        'licenses':['get_available_solvers','available_solvers']}.items()}
    info['run_solver']=callable(getattr(m,'run_solver',None))
    return info


def vba_info(project,folder):
    """Best-effort read-only probes, isolated so unsupported macros do not block others."""
    call=getattr(getattr(project,'schematic',None),'execute_vba_code',None)
    if not callable(call):
        return {}
    out={}
    for key,body in [('parameters','''For i = 0 To GetNumberOfParameters - 1
    Print #h, GetParameterName(i) & " = " & GetParameterSValue(i)
Next i'''),('ports','Print #h, CStr(Port.GetNumberOfPorts)'),('mesh','Print #h, CStr(Mesh.GetNumberOfMeshCells)')]:
        path=(Path(folder)/(uuid4().hex+'.txt')).resolve()
        if any(x in str(path) for x in ['"','\n','\r']):
            raise ValueError('Đường dẫn không hợp lệ.')
        code=f'''Sub Main()
Dim i As Long, h As Integer
h = FreeFile
Open "{path}" For Output As #h
{body}
Print #h, "UAD_OK"
Close #h
End Sub'''
        try:
            if call(code) is False:
                continue
            lines=path.read_text(encoding='utf8',errors='replace').splitlines()
            if lines and lines[-1]=='UAD_OK':
                out[key]=lines[:-1] if key=='parameters' else int(lines[0])
        except Exception:
            continue
        finally:
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass
    return out


def plan_run(profile,info,snapshot):
    p=profile.check()
    if not info.get('run_solver') or info.get('running') is True:
        raise RuntimeError('Solver đang bận hoặc không có run_solver.')
    if p.solver!='keep' and isinstance(info.get('licenses'),(list,tuple)) and SOLVERS[p.solver] not in info['licenses']:
        raise ValueError('CST không liệt kê solver này trong danh sách khả dụng.')
    if p.solver in ('td','fd') and info.get('ports') in (0,[]):
        raise ValueError('Không tìm thấy cổng. Kiểm tra excitation trong CST.')
    reason=''
    device=p.device
    if device=='gpu':
        if not (p.solver=='td' or (p.solver=='keep' and info.get('solver')=='HF Time Domain')):
            reason='GPU tự động chỉ hỗ trợ HF Time Domain. Chọn rõ solver trước khi chạy.'
        else:
            reason=guard(snapshot,p.gpu_count,p.min_ram,p.min_vram)
        if reason:
            if not p.fallback:
                raise ValueError(reason)
            device='cpu'
    if info.get('GHz') and not p.override:
        band=info['GHz']
        if isinstance(band,(tuple,list)) and len(band)==2 and all(isinstance(v,(int,float)) for v in band) and not 0<=band[0]<band[1]:
            raise ValueError('Dải tần của dự án không hợp lệ.')
    if snapshot and snapshot.ram_available_gib is not None and snapshot.ram_available_gib<p.min_ram:
        raise ValueError('RAM trống thấp hơn ngưỡng cấu hình.')
    steps=[]
    if p.solver!='keep':
        steps.append(('Solver',f'ChangeSolverType "{SOLVERS[p.solver]}"'))
    if p.override:
        steps.append(('Band',f'Solver.FrequencyRange "{p.low:.12g}", "{p.high:.12g}"'))
    if p.threads:
        steps.append(('Threads',f'With Solver\n .UseParallelization "True"\n .MaximumNumberOfThreads "{p.threads}"\nEnd With'))
    if device=='gpu':
        steps.append(('GPU',session_gpu_code(p.gpu_count)))
    elif device=='cpu':
        steps.append(('CPU','Solver.HardwareAcceleration "False"'))
    return steps,reason


def evidence(messages):
    lines=str(messages).splitlines()
    negatives=r'not used|not supported|disabled|no (?:suitable |compatible )?gpu|failed|unavailable|fallback|falling back|not available|cannot|could not|without gpu|using 0 gpu'
    positive=r'\busing\s+(?:[1-9]\d*\s+)?(?:nvidia\s+)?gpu(?:s| device)?\b|\bgpu (?:acceleration|computing)\s+(?:is )?active\b'
    for line in reversed(lines):
        if re.search(negatives,line,re.I) and re.search('gpu|cuda|fallback|falling back',line,re.I):
            return 'negative',line
        if re.search(positive,line,re.I) and not re.search('request|will use|test|could not|not using|disabled|avoid|instead of',line,re.I):
            return 'positive',line
    return 'unknown',''


def messages(project):
    m=probe([project,model(project)],['get_messages','get_solver_messages'])
    return m.splitlines() if isinstance(m,str) else ([str(x) for x in m] if isinstance(m,(list,tuple)) else [])


def execute(controller,profile,steps,folder):
    from simulation.telemetry import measured
    folder=Path(folder)
    log=folder/'run.json'
    project=controller.project
    path=Path(controller.project_path).resolve()
    report=dict(project=str(path),started=datetime.now().isoformat(),profile=asdict(profile),
                status='preparing',gpu='unknown',steps=[])
    start=time.monotonic()
    write(log,report)
    try:
        if not path.is_file() or not inspect_project(project)['run_solver']:
            raise RuntimeError('Cần dự án CST đã lưu và API solver.')
        if probe([model(project)],['is_solver_running']) is True:
            raise RuntimeError('CST đang chạy.')
        before=messages(project)
        for title,code in steps:
            if controller.execute_vba('UAD 190 • '+title,code) is False:
                raise RuntimeError('CST từ chối '+title)
            report['steps'].append(title)
        controller.save_project()
        report['status']='running'
        write(log,report)
        with measured(controller,'Control Center',path,'session',profile.gpu_count if 'GPU' in report['steps'] else 0):
            if model(project).run_solver() is False:
                raise RuntimeError('CST trả về lỗi solver. Xem Messages.')
            controller.save_project()
        report['status']='returned'
    except Exception as exc:
        report.update(status='failed',error=str(exc))
        raise
    finally:
        report['seconds']=time.monotonic()-start
        try:
            after=messages(project)
            new=after[len(before):] if 'before' in locals() and after[:len(before)]==before else []
            text='\n'.join(new)
            report['gpu'],report['gpu_line']=evidence(text)
            (folder/'messages.log').write_text(text,encoding='utf8')
        finally:
            write(log,report)
    return report


def attach(connection,pid):
    """Use an existing DE only. No implicit launch or quit."""
    if type(pid)!=int or pid<=0:
        raise ValueError('PID CST không hợp lệ.')
    if connection.interface is None:
        connection.detect_api()
    env=connection.interface.DesignEnvironment.connect(pid)
    if env is None:
        raise RuntimeError('Không gắn được vào CST.')
    connection.design_environment=env
    connection.connected=True
    connection.owned_pid=None
    return env


def select_open(controller,path):
    env=controller.require_connection()
    project=env.get_open_project(str(path))
    if project is None:
        raise RuntimeError('CST không trả dự án đã mở.')
    controller.project=project
    controller.project_path=Path(path).resolve()
    return project


def attached_run(interface,pid,path,resource_root,profile,steps,folder):
    """Create a separate API handle on the worker thread, targeting the same CST PID."""
    from cst_engine.cst_connection import CSTConnection
    from cst_engine.cst_controller import CSTController
    connection=CSTConnection('.')
    connection.interface=interface
    attach(connection,pid)
    controller=CSTController(connection)
    controller.resource_root=resource_root
    select_open(controller,path)
    return execute(controller,profile,steps,folder)
