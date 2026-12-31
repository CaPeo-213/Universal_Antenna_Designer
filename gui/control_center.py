"""CST session controls plus the persistent resource/queue dashboard."""
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
import json,time
from concurrent.futures import ThreadPoolExecutor
from PySide6.QtCore import Qt,QProcess,QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QGridLayout,QLabel,QPlainTextEdit,
    QComboBox,QCheckBox,QSpinBox,QDoubleSpinBox,QMessageBox,QFileDialog,QPushButton)
from gui.resources import ResourceDialog,note
from simulation import control as ctl,resources
from cst_engine.cst_connection import CSTConnection
from cst_engine.pdf_generation import submit,new_path
from core.config import VERSION


class ControlCenter(ResourceDialog):
    def __init__(self,host,sampler=resources.collect):
        self.task=None
        self.direct=False
        self.recent={}
        self.last_folder=None
        super().__init__(host,sampler)
        self.c=host.controller
        self.worker=ThreadPoolExecutor(max_workers=1,thread_name_prefix='CST-session')
        self.setWindowTitle(f'UAD {VERSION} • Simulation Control Center')
        self.heading.setText('SIMULATION CONTROL CENTER   /   CST 2024')
        self.resize(1240,810)
        self.setWindowFlags(self.windowFlags()|Qt.WindowMaximizeButtonHint)
        section=QWidget()
        self.tabs.insertTab(0,section,'Điều khiển')
        self.tabs.setCurrentIndex(0)
        lay=QVBoxLayout(section)
        self.inputs=QWidget()
        box=QVBoxLayout(self.inputs)
        box.setContentsMargins(0,0,0,0)
        lay.addWidget(self.inputs)
        def row(parent=box):
            h=QHBoxLayout()
            parent.addLayout(h)
            return h
        def btn(bar,title,fn):
            b=QPushButton(title)
            b.setAutoDefault(False)
            b.clicked.connect(lambda _:self.safe(fn))
            bar.addWidget(b)
            return b
        line=row()
        self.pid=QComboBox()
        self.pid.setMinimumWidth(105)
        line.addWidget(self.pid)
        btn(line,'Tìm phiên',self.scan)
        btn(line,'Kết nối',self.connect_session)
        btn(line,'Mở .cst…',self.open_project)
        btn(line,'Dựng từ JSON…',self.generate)
        btn(line,'Lưu dự án',self.save_project)
        btn(line,'Lưu và đóng dự án',self.close_project)
        line=row()
        self.projects=QComboBox()
        self.projects.setMinimumContentsLength(25)
        self.projects.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        line.addWidget(self.projects,1)
        btn(line,'Đồng bộ',self.refresh_projects)
        btn(line,'Chọn dự án',self.select)
        btn(line,'Đọc tham số / cổng',self.read_info)
        self.target=note('')
        self.target.setStyleSheet('background:#e2f1f1;color:#154965;padding:7px')
        box.addWidget(self.target)
        line=row()
        self.solver=QComboBox()
        self.device=QComboBox()
        for w,catalog in [(self.solver,ctl.SOLVERS),(self.device,ctl.DEVICES)]:
            for k,title in catalog.items():
                w.addItem(title,k)
            line.addWidget(w)
        def spin(line,label,minimum,maximum,default,integer=False):
            line.addWidget(QLabel(label))
            w=QSpinBox() if integer else QDoubleSpinBox()
            if not integer:
                w.setDecimals(6)
                w.setSingleStep(.1)
            w.setRange(minimum,maximum)
            w.setValue(default)
            line.addWidget(w)
            return w
        self.ngpu=spin(line,'Số GPU',1,16,1,True)
        self.cpu=spin(line,'Luồng CPU',0,1024,0,True)
        self.cpu.setSpecialValueText('Giữ nguyên')
        self.fallback=QCheckBox('Cho phép về CPU trước khi chạy')
        line.addWidget(self.fallback)
        line=row()
        self.override=QCheckBox('Đổi dải GHz')
        line.addWidget(self.override)
        self.fmin=spin(line,'Từ',0,10000,3.6)
        self.fmax=spin(line,'Đến',0,10000,4.)
        self.ram=spin(line,'RAM trống ≥ GiB',0,10000,2)
        self.vram=spin(line,'VRAM/GPU ≥ GiB',0,10000,2)
        line=row()
        self.background=QCheckBox('Theo dõi trực tiếp qua PID đang mở')
        self.background.setToolTip('Luồng riêng gắn đúng phiên CST qua PID. Bỏ chọn để chạy đồng bộ trên luồng chính nếu API không hỗ trợ.')
        line.addWidget(self.background)
        btn(line,'Nạp cấu hình…',self.load_profile)
        btn(line,'Lưu cấu hình…',self.save_profile)
        btn(line,'Kiểm tra trước khi chạy',self.preflight)
        self.run_btn=btn(line,'Chạy solver CST',self.launch)
        self.run_btn.setStyleSheet('background:#116579;color:white;padding:7px;font-weight:bold')
        line=row()
        line.addWidget(QLabel('Đọc mạng CST • Đơn vị gốc'))
        self.unit=QComboBox()
        self.unit.addItems(['GHz','MHz','kHz','Hz'])
        line.addWidget(self.unit)
        self.zref=spin(line,'Z gốc (Ω)',0.01,1e6,50)
        self.run_id=spin(line,'Run ID',-1,1000000,-1,True)
        self.run_id.setSpecialValueText('Mặc định')
        line.addStretch()
        btn(line,'Mesh',self.mesh_designer)
        btn(line,'Port && Boundary',self.port_designer)
        self.log=QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(3000)
        self.log.setStyleSheet('background:#102a39;color:#e1f3f5;font-family:Consolas;padding:5px')
        lay.addWidget(self.log,1)
        foot=row(lay)
        self.stop_btn=btn(foot,'Yêu cầu dừng',self.stop_solver)
        self.stop_btn.setEnabled(False)
        self.stop_btn.setToolTip('Chỉ khi chạy nền và API hỗ trợ. Nếu nút bị khóa, dùng Stop trong CST.')
        self.sparams=btn(foot,'S-Parameters…',self.results)
        self.network=btn(foot,'Mạng nhiều cổng…',self.analyze)
        btn(foot,'Đọc log GPU…',self.gpu_log)
        btn(foot,'Thư mục chạy',self.browse)
        self.connect_status=note('')
        foot.addWidget(self.connect_status,1)
        self.device.currentIndexChanged.connect(self.fields)
        self.override.toggled.connect(self.fields)
        self.fields()
        self.refresh_projects()
        self.say('Dự án mở dùng API cùng phiên. Hàng đợi dành cho file Time Domain đã đóng. Không chạy hai chế độ cùng lúc.')
        self.say('Giữ solver và cấu hình CST để chạy theo thiết lập sẵn. Kiểm tra license, đơn vị GHz, mesh và cổng trong CST.')

    def port_designer(self):
        from gui.port_designer import Designer
        d=Designer(self.host,self)
        try:
            d.exec()
        finally:
            d.deleteLater()
            self.refresh_projects()

    def mesh_designer(self):
        from gui.mesh_designer import Designer
        d=Designer(self.host,self)
        try:
            d.exec()
            if d.measured:
                self.cells.setValue(min(d.measured,self.cells.maximum()))
        finally:
            d.deleteLater()
            self.refresh_projects()

    def say(self,text):
        self.log.appendPlainText(datetime.now().strftime('%H:%M:%S')+'  '+str(text))

    def safe(self,fn):
        try:
            fn()
        except Exception as exc:
            self.say('LỖI • '+str(exc))
            QMessageBox.warning(self,'Simulation Control Center',str(exc))

    def fields(self,*args):
        for w in (self.ngpu,self.fallback,self.vram):
            w.setEnabled(self.device.currentData()=='gpu')
        for w in (self.fmin,self.fmax):
            w.setEnabled(self.override.isChecked())

    def profile(self):
        return ctl.Profile(self.solver.currentData(),self.device.currentData(),self.ngpu.value(),
            self.cpu.value(),self.fallback.isChecked(),self.override.isChecked(),
            self.fmin.value(),self.fmax.value(),self.ram.value(),self.vram.value()).check()

    def restore(self,p):
        p.check()
        self.solver.setCurrentIndex(self.solver.findData(p.solver))
        self.device.setCurrentIndex(self.device.findData(p.device))
        for w,val in [(self.ngpu,p.gpu_count),(self.cpu,p.threads),(self.fmin,p.low),
                      (self.fmax,p.high),(self.ram,p.min_ram),(self.vram,p.min_vram)]:
            w.setValue(val)
        self.override.setChecked(p.override)
        self.fallback.setChecked(p.fallback)
        self.fields()

    def load_profile(self):
        path,_=QFileDialog.getOpenFileName(self,'Cấu hình',str(self.host.project_dir),'JSON (*.json)')
        if path:
            self.restore(ctl.Profile.load(path))
            self.say('Đã nạp '+path)

    def save_profile(self):
        path,_=QFileDialog.getSaveFileName(self,'Lưu cấu hình',str(self.host.project_dir/'simulation.json'),'JSON (*.json)')
        if path:
            self.profile().save(path)
            self.say('Đã lưu '+path)

    def scan(self):
        c=self.c.connection
        if c.interface is None:
            c.detect_api()
        self.pid.clear()
        for pid in sorted(c._running() or []):
            self.pid.addItem('PID '+str(pid),pid)
        self.pid.addItem('Phiên mới',0)
        self.say('Chọn PID có sẵn để tránh mở thêm cửa sổ CST.')

    def connect_session(self):
        c=self.c.connection
        if not c.connected:
            if not self.pid.count():
                self.scan()
            pid=self.pid.currentData()
            if pid:
                ctl.attach(c,pid)
            else:
                c.connect()
        self.refresh_projects()

    def refresh_projects(self):
        c=self.c.connection
        env=c.design_environment
        self.pid.setEnabled(not c.connected)
        self.projects.clear()
        paths=CSTConnection._projects(env) if c.connected else []
        for path in paths or []:
            if isinstance(path,(str,Path)):
                self.projects.addItem(str(path))
        if self.c.project_path:
            path=str(self.c.project_path)
            if self.projects.findText(path)<0:
                self.projects.addItem(path)
            self.projects.setCurrentText(path)
        pid=CSTConnection._pid(env) if c.connected else None
        self.target.setText(('CST • PID '+str(pid or '?') if c.connected else 'Chưa kết nối')+
                            '    |    Dự án đích • '+str(self.c.project_path or 'Chưa chọn'))
        supported=bool(pid and callable(getattr(env,'get_open_project',None)) and
                       callable(getattr(getattr(c.interface,'DesignEnvironment',None),'connect',None)))
        self.background.setEnabled(supported)
        self.background.setChecked(supported)
        self.host.sync()

    def select(self):
        path=self.projects.currentText()
        if not path:
            raise ValueError('Không có dự án trong danh sách.')
        if str(self.c.project_path)!=path:
            ctl.select_open(self.c,path)
        self.refresh_projects()
        self.read_info()

    def open_project(self):
        path,_=QFileDialog.getOpenFileName(self,'Mở dự án',str(self.host.project_dir),'CST (*.cst *.CST)')
        if not path:
            return
        self.connect_session()
        index=next((i for i in range(self.projects.count()) if Path(self.projects.itemText(i)).resolve()==Path(path).resolve()),-1)
        if index>=0:
            self.projects.setCurrentIndex(index)
            self.select()
            return
        self.c.open_project(path)
        self.refresh_projects()
        self.read_info()

    def generate(self):
        path,_=QFileDialog.getOpenFileName(self,'Thiết kế UAD',str(self.host.project_dir),'JSON (*.json)')
        if not path:
            return
        job=ctl.build(Path(path))
        report=ctl.describe(job)
        self.say('Thiết kế • '+json.dumps(report,ensure_ascii=False))
        dest,_=QFileDialog.getSaveFileName(self,'Dự án mới',str(self.host.project_dir/(Path(path).stem+'.cst')),'CST (*.cst)')
        if not dest:
            return
        self.connect_session()
        def save(root,data):
            target=Path(root)/(datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.json')
            ctl.write(target,data)
            return target
        result=submit(self.host.vba_engine,job,new_path(dest),self.directory/'models',save_record=save)
        self.recent[str(self.c.project_path)]=report
        self.say(result.get('warning') or 'Đã dựng và lưu '+str(self.c.project_path))
        self.refresh_projects()

    def save_project(self):
        self.say('Đã lưu '+str(self.c.save_project()))
        self.refresh_projects()

    def close_project(self):
        if self.c.project is not None and QMessageBox.question(self,'CST','Lưu thay đổi và đóng dự án đích?')==QMessageBox.Yes:
            self.c.close_project(save=True)
            self.refresh_projects()

    def require(self):
        if not self.c.connection.connected or self.c.project is None or not self.c.project_path:
            raise ValueError('Mở, chọn hoặc dựng một dự án CST trước.')
        if not Path(self.c.project_path).is_file():
            raise ValueError('Hãy lưu dự án trước.')
        return self.c.project

    def read_info(self):
        project=self.require()
        info=ctl.inspect_project(project)
        extra=ctl.vba_info(project,self.directory)
        if 'parameters' in extra:
            info['parameters']=extra.pop('parameters')
        if extra.get('mesh',0)>0:
            self.cells.setValue(min(extra['mesh'],self.cells.maximum()))
        self.say(json.dumps(dict(API=info,VBA=extra),indent=2,ensure_ascii=False,default=str))
        self.say('null = API không cung cấp. Port VBA có thể chỉ đếm cổng waveguide.')
        return info

    def preflight(self):
        project=self.require()
        p=self.profile()
        info=ctl.inspect_project(project)
        meta=self.recent.get(str(self.c.project_path))
        self.say('Dự án • '+str(self.c.project_path))
        if not meta and getattr(self.c,'last_build',None):
            owner,build=self.c.last_build
            if owner is project:
                try:
                    meta=ctl.describe(build)
                except ValueError as exc:
                    self.say('Cần kiểm tra mô hình trong CST • '+str(exc))
        if meta:
            self.say('Khi dựng bằng UAD • '+json.dumps(meta,ensure_ascii=False))
        self.say('API • '+json.dumps(info,ensure_ascii=False,default=str))
        self.say('Chưa xác minh tự động • license thực, tiếp xúc, giao khối và các thuộc tính null. Kiểm tra trong CST trước khi chạy.')
        if self.snapshot is None or time.time()-self.snapshot.timestamp>8:
            self.snapshot=self.sampler(self.queue.install_dir)
        steps,reason=ctl.plan_run(p,info,self.snapshot)
        self.say('Ước lượng theo thẻ mesh • '+self.estimate_label.text())
        if reason:
            self.say('Chuyển về CPU • '+reason)
        self.say('Lệnh thay đổi • '+('\n'.join(code for _,code in steps) or 'Không thay đổi cấu hình'))
        return p,steps,reason

    def launch(self):
        if not self.can_close() or self.queue.enabled:
            raise RuntimeError('Chờ lượt hiện tại và tạm dừng hàng đợi.')
        p,steps,reason=self.preflight()
        project=self.c.project
        path=self.c.project_path
        bg=self.background.isChecked()
        question=f'Chạy và lưu thay đổi, kết quả vào {path}?\n'+(' • '.join(k for k,_ in steps) or 'Giữ cấu hình hiện tại')
        if reason:
            question+='\nCPU • '+reason
        if not bg:
            question+='\nChạy đồng bộ. Giao diện có thể tạm ngừng phản hồi đến khi CST trả về.'
        if QMessageBox.question(self,'Chạy solver',question+'\nĐã kiểm tra cổng, vật liệu, lưới và license?',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:
            return
        if self.c.project is not project or self.c.project_path!=path:
            raise RuntimeError('Dự án đích đã thay đổi.')
        self.last_folder=self.directory/'control'/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        self.last_folder.mkdir(parents=True)
        self.started=time.monotonic()
        ctl.write(self.last_folder/'request.json',dict(profile=asdict(p),steps=steps,fallback=reason,project=str(path)))
        m=ctl.model(project)
        self.stop_method=next((getattr(m,name) for name in ('abort_solver','stop_solver')
                               if callable(getattr(m,name,None))),None) if bg else None
        self.direct=True
        try:
            self.refresh_queue()
            if bg:
                c=self.c.connection
                self.task=self.worker.submit(ctl.attached_run,c.interface,CSTConnection._pid(c.design_environment),
                    path,str(self.directory),p,steps,self.last_folder)
                self.say('Đang gắn vào đúng phiên CST. Theo dõi tài nguyên trong thẻ Tổng quan.')
                return
            self.c.resource_root=str(self.directory)
            self.finish_run(ctl.execute(self.c,p,steps,self.last_folder))
        finally:
            if self.task is None:
                self.direct=False
                self.refresh_queue()
                self.refresh_history()

    def stop_solver(self):
        if not self.direct or not self.task or self.task.done():
            return
        if QMessageBox.question(self,'Dừng','Yêu cầu CST dừng solver của dự án đích? Kết quả có thể chưa đầy đủ.',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:
            return
        if not self.task or self.task.done():
            return
        m=ctl.model(self.c.project)
        if not callable(self.stop_method) or ctl.probe([m],['is_solver_running']) is not True:
            raise RuntimeError('Chưa xác nhận được solver đang chạy. Hãy dùng Stop trong CST.')
        if self.stop_method() is False:
            raise RuntimeError('CST từ chối dừng.')
        self.stop_method=None
        self.say('Đã gửi yêu cầu dừng. Chờ CST trả về và kiểm tra kết quả.')
        ctl.write(self.last_folder/'stop.json',dict(requested=datetime.now().isoformat()))

    def finish_run(self,report):
        self.say(f"CST trả về sau {report['seconds']:.2f} s • GPU {report['gpu']} {report['gpu_line']}")
        self.say('Đã lưu. Kiểm tra hội tụ và kết quả trong CST. Nhật ký • '+str(self.last_folder))

    def tick(self):
        super().tick()
        if self.direct and self.task is not None:
            self.connect_status.setText(f'Đang chạy • {time.monotonic()-self.started:.0f} s')
            if self.task.done():
                try:
                    self.finish_run(self.task.result())
                except Exception as exc:
                    self.say('Lỗi phiên CST • '+str(exc)+' • Kiểm tra CST trước khi thử lại. Không tự chạy lần hai.')
                self.task=None
                self.direct=False
                self.connect_status.setText('Đã kết thúc')
                self.refresh_queue()
                self.refresh_history()

    def refresh_queue(self):
        super().refresh_queue()
        if not hasattr(self,'inputs'):
            return
        active=not self.can_close() or self.queue.enabled
        for w in (self.inputs,self.sparams,self.network):
            w.setEnabled(not active)
        self.stop_btn.setEnabled(self.direct and self.task is not None and callable(self.stop_method))
        if self.direct:
            for w in (self.start_button,self.bench_button,self.close_button):
                w.setEnabled(False)

    def gate(self,job):
        env=self.c.connection.design_environment
        for name in CSTConnection._projects(env) or []:
            if isinstance(name,(str,Path)) and Path(name).resolve()==Path(job.path):
                return 'Dự án còn mở trong CST. Tạm dừng hàng đợi và đóng dự án trước.'
        return super().gate(job)

    def results(self):
        from results.viewer import Viewer
        d=Viewer(self,self.c.project_path)
        d.exec()
        d.deleteLater()

    def analyze(self):
        from gui.multiport import Analyzer
        from results.mimo import cst
        self.require()
        n=cst(self.c.project_path,self.unit.currentText(),None if self.run_id.value()<0 else self.run_id.value(),self.zref.value())
        d=Analyzer(self.host)
        d.load(n)
        d.exec()
        d.deleteLater()

    def gpu_log(self):
        name,_=QFileDialog.getOpenFileName(self,'Nhật ký solver',str(self.last_folder or self.directory),'Logs (*.txt *.log *.out);;All (*)')
        if name:
            with open(name,'rb') as stream:
                stream.seek(max(0,Path(name).stat().st_size-4_000_000))
                state,line=ctl.evidence(stream.read().decode('utf8','replace'))
            self.say(f'Log đã chọn • {state} • {line or "Không đủ bằng chứng GPU"}')

    def browse(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.last_folder or self.directory)))

    def can_close(self):
        return not self.direct and super().can_close()

    def shutdown(self):
        super().shutdown()
        if hasattr(self,'worker'):
            self.worker.shutdown(wait=False,cancel_futures=True)
