"""UAD Parametric Study Pro. Deterministic sampling, per-case checkpoints and solver adapters."""
import ast
import csv
import hashlib
import itertools
import json
import math
import operator
import re
import shutil
import sys
import time
from copy import deepcopy
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

import numpy as np
from scipy.stats import qmc,rankdata
from simulation import control

MODES=('Linear','Log','Custom','Grid','Random','Latin Hypercube','DOE','OFAT')
METRICS=('f0_GHz','S11_dB','S21_dB','S11min_dB','BW_MHz','Gain_dBi','HPBW_deg','Efficiency_pct')
MAX=5000
OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,
     ast.Lt:operator.lt,ast.LtE:operator.le,ast.Gt:operator.gt,ast.GtE:operator.ge,ast.Eq:operator.eq,ast.NotEq:operator.ne}


def scalar(x):
    if isinstance(x,bool) or not math.isfinite(float(x)) or abs(float(x))>1e15:
        raise ValueError('Giá trị số không hợp lệ.')
    return float(x)


def expression(text,resolve):
    if len(text)>300: raise ValueError('Biểu thức quá dài.')
    def visit(n):
        if isinstance(n,ast.Name): return resolve(n.id)
        if isinstance(n,ast.Constant) and type(n.value) in (float,int): return scalar(n.value)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):
            return visit(n.operand)*(-1 if isinstance(n.op,ast.USub) else 1)
        if isinstance(n,ast.BinOp) and type(n.op) in OPS:
            return scalar(OPS[type(n.op)](visit(n.left),visit(n.right)))
        if isinstance(n,ast.Compare) and len(n.ops)==1 and type(n.ops[0]) in OPS:
            return OPS[type(n.ops[0])](visit(n.left),visit(n.comparators[0]))
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and not n.keywords and n.func.id in ('abs','sqrt','min','max'):
            return scalar(dict(abs=abs,sqrt=math.sqrt,min=min,max=max)[n.func.id](*(visit(a) for a in n.args)))
        raise ValueError('Cú pháp công thức không hỗ trợ.')
    return visit(ast.parse(text.strip(),mode='eval').body)


def variable(name,value,target=None,unit='',locked=True):
    v=scalar(value)
    d=abs(v)*.1 or .1
    return dict(name=name,target=target or name,unit=unit,base=v,low=v-d,high=v+d,step=d/2,
                custom='',formula='',locked=locked)


def lookup(obj,path,value=None):
    keys=path.split('.')
    for i,key in enumerate(keys):
        k=int(key) if isinstance(obj,list) and key.isdigit() else key
        v=obj[k]
        if i==len(keys)-1:
            if type(v) not in (int,float): raise ValueError('Đích phải là số • '+path)
            if value is not None: obj[k]=int(value) if type(v)==int and float(value).is_integer() else value
            return v
        obj=v


def inputs(data):
    from antennas.patch.patch_parameters import GEOMETRY_FIELDS
    if data.get('antenna_type') in GEOMETRY_FIELDS:
        from simulation.setup import model_history
        p=data['parameters']
        dims,_=model_history(data['antenna_type'],p)
        p['geometry_overrides']={k:dims[k] for k in GEOMETRY_FIELDS[data['antenna_type']]}
    out=[]
    def walk(d,prefix):
        if isinstance(d,(list,dict)):
            for k,v in (d.items() if isinstance(d,dict) else enumerate(d)): walk(v,prefix+'.'+str(k))
        elif type(d) in (int,float):
            name=re.sub('[^A-Za-z0-9_]','_',prefix)
            out.append(variable(name,d,prefix,'mm' if name.endswith('_mm') else ''))
    for key in ('parameters','design','source','settings','pcb','filter'):
        if key in data: walk(data[key],key)
    return out


def cases(cfg):
    mode=cfg['method']
    variables=cfg['variables']
    size=cfg['samples']
    if not 1<=len(variables)<=512: raise ValueError('Cần từ 1 đến 512 biến.')
    if mode not in MODES or type(size)!=int or not 1<=size<=MAX: raise ValueError('Phương pháp hoặc số mẫu không hợp lệ.')
    names=set()
    targets=set()
    axes=[]
    for v in variables:
        n=v['name']
        target=v['target']
        if not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',n) or n.lower() in names or target.lower() in targets or not target:
            raise ValueError('Tên biến hoặc đích trùng / không hợp lệ • '+n)
        names.add(n.lower())
        targets.add(target.lower())
        scalar(v['base'])
        if cfg['backend']=='CST' and not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',target):
            raise ValueError('Tên biến CST không hợp lệ.')
        if v['locked'] or v['formula']: continue
        if mode!='Custom' and not (mode in ('Grid','OFAT') and v['custom']) and scalar(v['low'])>=scalar(v['high']): raise ValueError(n+' cần Min < Max.')
        axes.append(v)
    if not axes: raise ValueError('Bỏ khóa ít nhất một biến độc lập.')
    if mode in ('Linear','Log','Custom') and len(axes)!=1: raise ValueError('Chọn một biến hoặc dùng Grid cho nhiều biến.')
    if mode=='Log' and (axes[0]['low']<=0 or size<2): raise ValueError('Log cần Min dương và từ 2 mẫu.')
    def levels(v):
        if mode=='Log': return np.geomspace(v['low'],v['high'],size)
        if mode=='DOE': return [v['low'],v['high']]
        if mode=='Custom' or (v['custom'] and mode in ('Grid','OFAT')):
            a=[scalar(k) for k in re.split(r'[,;\s]+',v['custom'].strip()) if k]
            if not 1<=len(a)<=MAX: raise ValueError('Kiểm tra danh sách giá trị.')
            return a
        if scalar(v['step'])<=0: raise ValueError('Step phải dương.')
        l,h,s=[Decimal(str(v[k])) for k in ('low','high','step')]
        count=int((h-l)//s)+1
        if count>MAX: raise ValueError('Quá nhiều mức.')
        return [float(l+s*i) for i in range(count)]
    if mode in ('Random','Latin Hypercube'):
        rng=np.random.default_rng(cfg['seed'])
        u=rng.random((size,len(axes))) if mode=='Random' else qmc.LatinHypercube(len(axes),seed=cfg['seed']).random(size)
        seq=qmc.scale(u,[v['low'] for v in axes],[v['high'] for v in axes])
    else:
        cols=[levels(v) for v in axes]
        baseline=[v['base'] for v in axes]
        if mode=='OFAT':
            if sum(map(len,cols))>MAX: raise ValueError('Quá nhiều lượt.')
            seq=[baseline]+[baseline[:j]+[x]+baseline[j+1:] for j,c in enumerate(cols) for x in c if x!=baseline[j]]
        else:
            if math.prod(map(len,cols))+(mode=='DOE')>MAX: raise ValueError('Vượt 5.000 tổ hợp.')
            seq=list(itertools.product(*cols))
            if mode=='DOE': seq.append([np.mean(c) for c in cols])
    results=[]
    defs={v['name']:v for v in variables}
    for row in seq:
        vals={v['name']:float(x) for v,x in zip(axes,row)}
        stack=set()
        def resolve(n):
            if n in vals: return vals[n]
            if n in stack or n not in defs: raise ValueError('Tham chiếu vòng hoặc thiếu biến • '+n)
            stack.add(n)
            v=defs[n]
            vals[n]=scalar(expression(v['formula'],resolve) if v['formula'] and not v['locked'] else v['base'])
            stack.remove(n)
            return vals[n]
        for k in defs: resolve(k)
        blocked=''
        for rule in cfg['rules'].splitlines():
            if not rule.strip(): continue
            ok=expression(rule,resolve)
            if type(ok)!=bool: raise ValueError('Ràng buộc cần phép so sánh.')
            if not ok: blocked=rule; break
        results.append(dict(id=len(results)+1,values=vals,blocked=blocked))
    return results


def signature(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,allow_nan=False,separators=(',',':')).encode()).hexdigest()


def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''): h.update(b)
    return h.hexdigest()


def key(cfg,case):
    actual={v['target']:case['values'][v['name']] for v in cfg['variables']}
    return signature(['194',cfg['backend'],cfg['source_hash'],cfg['settings'],actual])


def measures(sweep,target):
    from results.data import samples,bands
    f=sweep.f
    s=sweep.s['1,1']
    def db(v): return float(20*np.log10(max(1e-15,abs(v))))
    out=dict.fromkeys(METRICS)
    i=int(np.argmin(abs(s)))
    out['S11min_dB']=db(s[i])
    if i not in (0,len(s)-1) and np.ptp(abs(s))>1e-12:
        out['f0_GHz']=float(f[i])
        for l,h,_ in bands(samples(f,s)):
            if l is not None and h is not None and l<=f[i]<=h: out['BW_MHz']=float(1000*(h-l))
    if f[0]<=target<=f[-1]:
        for name,k in [('S11_dB','1,1'),('S21_dB','2,1')]:
            if k in sweep.s: out[name]=db(np.interp(target,f,sweep.s[k]))
    return out


def far_metrics(path,target,pol,az):
    from radiation.analysis import spheres
    item=next((s for s in spheres(path) if abs(s.r.GHz-target)<1e-7),None)
    if item is None: raise ValueError('Không có monitor đúng tần số mục tiêu.')
    r=item.metrics(pol,az)
    return dict(Gain_dBi=r['gain'],HPBW_deg=r['AZ_HPBW'],Efficiency_pct=r['radiation_pct'])


def sensitivity(rows,axes,metric):
    # Deduplicate effective designs so cache hits cannot skew the ranking.
    unique={r['key']:r for r in rows if r.get('metrics',{}).get(metric) is not None}
    result=[]
    for x in axes:
        a=np.array([r['values'][x] for r in unique.values()])
        y=np.array([r['metrics'][metric] for r in unique.values()])
        if len(a)<3 or not np.ptp(a) or not np.ptp(y): continue
        corr=float(np.corrcoef(a,y)[0,1])
        rho=float(np.corrcoef(rankdata(a),rankdata(y))[0,1])
        slope=float(np.dot(a-a.mean(),y-y.mean())/np.dot(a-a.mean(),a-a.mean()))
        result.append(dict(name=x,pearson=corr,spearman=rho,slope=slope,n=len(a)))
    return sorted(result,key=lambda r:-abs(r['spearman']))


def change_code(values,delete=()):
    lines=[]
    for name in [*values,*delete]:
        if not re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',name): raise ValueError('Tên CST không hợp lệ.')
    for name,v in values.items(): lines.append(f'StoreParameter "{name}", "{scalar(v):.15g}"')
    for name in delete: lines.append(f'DeleteParameter "{name}"')
    return 'Sub Main()\n'+'\n'.join(lines)+'\nRebuild\nEnd Sub'


def modify(project,values,delete=()):
    if control.inspect_project(project)['running'] is True: raise RuntimeError('Solver đang bận.')
    if project.schematic.execute_vba_code(change_code(values,delete)) is False:
        raise RuntimeError('CST từ chối sửa tham số hoặc Rebuild.')


def cst_inputs(project,folder):
    data=control.vba_info(project,folder).get('parameters',[])
    out=[]
    for line in data:
        k,_,val=line.partition('=')
        try: out.append(variable(k.strip(),float(val.strip().replace(',','.'))))
        except ValueError: continue
    return out


class Solver:
    def __init__(self):
        self.c=None

    def close(self):
        from simulation.acceleration import shutdown_worker
        if self.c is not None: shutdown_worker(self.c)

    def __call__(self,cfg,folder,source,case):
        from simulation.advanced_mesh import Sweep,load
        from simulation.rf_circuit import Ladder
        from simulation.sweep import radiation
        from cst_engine.pdf_generation import submit
        from cst_engine.vba_engine import VBAEngine
        from cst_engine.cst_controller import CSTController
        from cst_engine.cst_connection import CSTConnection
        from core.config import load_yaml
        opts=cfg['settings']
        freq=opts['GHz']
        values={v['target']:case['values'][v['name']] for v in cfg['variables']}
        warnings=[]
        if cfg['backend']!='CST':
            data=json.loads(source.read_text(encoding='utf-8-sig'))
            for k,v in values.items(): lookup(data,k,v)
            control.write(folder/'design.json',data)
            if cfg['backend']=='RF':
                if data.get('format')!='uad-rf-187': raise ValueError('Cần RF Circuit dạng ladder.')
                net=Ladder(**data['design']).simulate()
                sw=Sweep(net.f,{f'{i+1},{j+1}':net.s[:,i,j] for i,j in np.ndindex(2,2)},'RF')
                return sw,measures(sw,freq),warnings
            job=control.build(folder/'design.json')
        if self.c is None:
            conf=load_yaml('cst_config.yaml')
            conn=CSTConnection(conf['cst_install_dir'],conf['python_api_paths'])
            conn.connect()
            self.c=CSTController(conn)
        c=self.c
        dst=folder/'case.cst'
        try:
            if cfg['backend']=='CST':
                shutil.copyfile(source,dst)
                c.open_project(dst)
                modify(c.project,values)
            else:
                submit(VBAEngine(c),job,dst,folder,save_record=lambda _,data:folder/'design.json')
            steps=[]
            if opts['gpu']:
                from simulation.acceleration import session_gpu_code
                steps=[('GPU',session_gpu_code(1))]
            control.execute(c,control.Profile(min_ram=0),steps,folder)
            sw=load(dst,opts['unit'])
            metrics=measures(sw,freq)
            if opts['far']:
                gain,eff,msg=radiation(c.project,folder,freq)
                metrics.update(Gain_dBi=gain,Efficiency_pct=eff)
                if msg: warnings.append(msg)
            return sw,metrics,warnings
        finally:
            if c.project is not None: c.close_project(save=False)


def create(parent,cfg,source):
    root=Path(parent)/('study_'+time.strftime('%Y%m%d_%H%M%S')+'_'+uuid4().hex[:6])
    plan=cases(cfg)
    root.mkdir(parents=True)
    name='source.cst' if cfg['backend']=='CST' else 'source.json'
    if name.endswith('cst'): shutil.copyfile(source,root/name)
    else: control.write(root/name,source)
    control.write(root/'points.json',plan)
    with (root/'points.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        out=csv.writer(fp)
        names=[v['name'] for v in cfg['variables']]
        out.writerow(['id',*names,'blocked'])
        for r in plan: out.writerow([r['id'],*[r['values'][k] for k in names],r['blocked']])
    cfg=dict(cfg,source_hash=digest(root/name),points_hash=digest(root/'points.json'),format='study194',file=name)
    control.write(root/'study.json',dict(cfg,checksum=signature(cfg)))
    return root


def read(root):
    root=Path(root)
    cfg=json.loads((root/'study.json').read_text(encoding='utf8'))
    if cfg.get('format')!='study194' or cfg['backend'] not in ('RF','UAD','CST') or cfg['file']!=('source.cst' if cfg['backend']=='CST' else 'source.json'):
        raise ValueError('Không phải dự án Parametric Study Pro.')
    saved=cfg.pop('checksum',None)
    if saved!=signature(cfg): raise ValueError('Cấu hình study.json đã thay đổi. Không tiếp tục trên dữ liệu cũ.')
    if digest(root/cfg['file'])!=cfg['source_hash']: raise ValueError('Nguồn đã thay đổi. Tạo nghiên cứu mới.')
    return cfg


def points(root,cfg):
    path=Path(root)/'points.json'
    if digest(path)!=cfg['points_hash']: raise ValueError('Danh sách tổ hợp đã thay đổi.')
    plan=json.loads(path.read_text(encoding='utf8'))
    if not 1<=len(plan)<=MAX: raise ValueError('Số lượt không hợp lệ.')
    for i,p in enumerate(plan,1):
        if p['id']!=i: raise ValueError('Sai thứ tự tổ hợp.')
        for v in cfg['variables']: scalar(p['values'][v['name']])
    return plan


def completed(root):
    rows=[]
    for p in sorted(Path(root).glob('result_????.json')):
        try:
            r=json.loads(p.read_text(encoding='utf8'))
            if r['id']!=int(p.stem[-4:]): continue
            if r['state'] in ('cached','solved'):
                if r.get('trace')!=f"trace_{r['id']:04d}.csv": continue
                if digest(Path(root)/r['trace'])!=r['trace_hash']: continue
            rows.append(r)
        except (KeyError,OSError,ValueError,TypeError): continue
    return rows


def cache_files(cache):
    return [p for p in Path(cache).glob('*.json') if re.fullmatch('[a-f0-9]{64}',p.stem) and not p.is_symlink()]


def trim(cache,mb):
    files=sorted(cache_files(cache),key=lambda p:p.stat().st_mtime_ns)
    size=sum(p.stat().st_size for p in files)
    for p in files:
        if size<=mb*1024**2: break
        size-=p.stat().st_size
        p.unlink(missing_ok=True)


def run(root,solver,notify=lambda r:None):
    from PySide6.QtCore import QLockFile
    root=Path(root)
    cache=root.parent/'cache194'
    cache.mkdir(exist_ok=True)
    lock=QLockFile(str(root.parent/'study194.lock'))
    if not lock.tryLock(0): raise RuntimeError('Một nghiên cứu đang chạy trong thư mục này.')
    try:
        cfg=read(root)
        plan=points(root,cfg)
        done={r['id']:r for r in completed(root)}
        for case in plan:
            if (root/'pause').exists(): break
            k=key(cfg,case)
            idx=case['id']
            dest=root/f'result_{idx:04d}.json'
            saved=done.get(idx)
            if saved and saved['key']==k and saved['state'] in ('solved','cached') and (root/saved['trace']).is_file(): continue
            row=dict(case,key=k,state='blocked',note=case['blocked'],metrics={},seconds=0.)
            if not case['blocked']:
                start=time.monotonic()
                file=cache/(k+'.json')
                try:
                    payload=None
                    if cfg['reuse'] and file.exists():
                        try:
                            entry=json.loads(file.read_text(encoding='utf8'))
                            if entry['key']==k and signature(entry['payload'])==entry['checksum']: payload=entry['payload']
                        except (OSError,ValueError,KeyError,TypeError): pass
                    if payload is None:
                        folder=root/f'case_{idx:04d}_{uuid4().hex[:6]}'
                        folder.mkdir()
                        sw,metrics,notes=solver(cfg,folder,root/cfg['file'],case)
                        sw.save(folder/'trace.csv')
                        payload=dict(metrics=metrics,notes=notes,trace=(folder/'trace.csv').read_text(encoding='utf8'))
                        row.update(state='solved',folder=folder.name)
                        if cfg['reuse']:
                            control.write(file,dict(key=k,payload=payload,checksum=signature(payload)))
                    else: row.update(state='cached')
                    trace=root/f'trace_{idx:04d}.csv'
                    trace.write_text(payload['trace'],encoding='utf8')
                    row.update(metrics=payload['metrics'],note=' | '.join(payload['notes']),trace=trace.name,trace_hash=digest(trace))
                except Exception as e:
                    row.update(state='error',note=str(e))
                row['seconds']=round(time.monotonic()-start,4)
            control.write(dest,row)
            notify(row)
            if row['state']=='error' and cfg['stop_error']: break
        trim(cache,cfg['quota'])
        return completed(root)
    finally:
        lock.unlock()


def export(path,rows,axes):
    with Path(path).open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f)
        out.writerow(['id','state','seconds',*axes,*METRICS,'note'])
        for r in rows:
            out.writerow([r['id'],r['state'],r['seconds'],*[r['values'][k] for k in axes],
                          *[r['metrics'].get(k) for k in METRICS],r['note']])


if __name__=='__main__':
    solver=Solver()
    try:
        run(Path(sys.argv[1]),solver,lambda r: print('UAD194 '+str(r['id'])+' '+r['state'],flush=True))
    finally:
        solver.close()
