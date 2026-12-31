"""Advanced Mesh Designer. CST calls stay on the session owner thread."""
import json
import numpy as np
from datetime import datetime
from pathlib import Path
from dataclasses import asdict
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QGridLayout,QLabel,QPushButton,
    QComboBox,QSpinBox,QDoubleSpinBox,QCheckBox,QTabWidget,QWidget,QTableWidget,QTableWidgetItem,
    QPlainTextEdit,QFileDialog,QMessageBox,QInputDialog,QHeaderView)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from simulation import advanced_mesh as am,control,resources

FIELDS=[
 ('density','Ô / λ',6,100),('passes','Tối đa lượt',1,12),('growth','Hệ số tăng',1.01,2.),
 ('fmax','Fmax • GHz',.001,10000.),('er','εr lớn nhất',1.,10000.),('divisions','Ô / chi tiết',1,20),
 ('xmin','Min • mm',.000001,10000.),('xmax','Max • mm',.000001,10000.),('limit','Giới hạn ô',1,2000000000),
 ('x','Miền X • mm',.001,1e6),('y','Miền Y • mm',.001,1e6),('z','Miền Z • mm',.001,1e6),
 ('ram','RAM cho phép • GiB',0.,1e6),('vram','VRAM • GiB',0.,1e6),('seconds','Giây / 1 triệu ô',.001,1e7),
 ('reference','Số ô đo mức đầu',0,2000000000)]
LABELS=['ΔS phức','Δf₀ MHz','ΔBW MHz','ΔGain dB','Δη điểm %']


def row(layout):
    h=QHBoxLayout()
    layout.addLayout(h)
    return h


def number(lo,hi,value):
    if type(hi)==int:
        w=QSpinBox()
    else:
        w=QDoubleSpinBox()
        w.setDecimals(6)
        w.setSingleStep(.01)
    w.setRange(lo,hi)
    w.setValue(value)
    return w


def table(lay,titles):
    w=QTableWidget(0,len(titles))
    w.setHorizontalHeaderLabels(titles)
    w.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    w.setEditTriggers(QTableWidget.NoEditTriggers)
    w.setSelectionBehavior(QTableWidget.SelectRows)
    w.setAlternatingRowColors(True)
    lay.addWidget(w)
    return w


def add(w,values):
    i=w.rowCount()
    w.insertRow(i)
    for j,x in enumerate(values):
        w.setItem(i,j,QTableWidgetItem('—' if x is None else f'{x:.6g}' if isinstance(x,float) else str(x)))


class Designer(QDialog):
    def __init__(self,host,center=None):
        super().__init__(center or host)
        self.host,self.center,self.c=host,center,host.controller
        self.root=Path(host.project_dir)
        self.measured=None
        self.busy=False
        self.runs=[]
        self.features=[]
        self.setWindowTitle('UAD 1.9.4   •   Advanced Mesh Designer')
        self.resize(1220,790)
        self.setWindowFlag(Qt.WindowMaximizeButtonHint)
        lay=QVBoxLayout(self)
        self.body=QWidget()
        lay.addWidget(self.body,1)
        box=QVBoxLayout(self.body)
        top=row(box)
        title=QLabel('ADVANCED MESH DESIGNER    /    CST 2024')
        title.setStyleSheet('font-size:17px;color:#126277;font-weight:bold')
        top.addWidget(title)
        top.addStretch()
        self.button(top,'Đọc thiết kế JSON',self.design)
        self.button(top,'Nạp cấu hình',self.restore)
        self.button(top,'Lưu cấu hình',self.save)
        self.tabs=QTabWidget()
        box.addWidget(self.tabs,1)
        def tab(name):
            page=QWidget()
            self.tabs.addTab(page,name)
            return QVBoxLayout(page)
        setup=tab('01   Lưới & tài nguyên')
        h=row(setup)
        self.preset=QComboBox()
        self.preset.addItems(list(am.PRESETS)+['Custom'])
        self.preset.setCurrentText('Balanced')
        self.kind=QComboBox()
        self.kind.addItems(['Hex','Tet'])
        self.gpu=QCheckBox('Tính ngân sách GPU')
        for w in [self.preset,self.kind,self.gpu]: h.addWidget(w)
        self.button(h,'Đọc RAM / VRAM',self.hardware)
        self.button(h,'Dự báo',self.preview)
        self.button(h,'Xem lệnh CST',self.history)
        g=QGridLayout()
        setup.addLayout(g)
        self.fields={}
        for i,(key,label,lo,hi) in enumerate(FIELDS):
            w=number(lo,hi,getattr(am.Plan(),key))
            self.fields[key]=w
            g.addWidget(QLabel(label),i//4,i%4*2)
            g.addWidget(w,i//4,i%4*2+1)
            if key in ('passes','density','divisions'):
                w.valueChanged.connect(lambda _:self.preset.setCurrentText('Custom'))
        self.preset.activated.connect(self.choose)
        self.info=QLabel()
        self.info.setWordWrap(True)
        self.info.setStyleSheet('padding:9px;background:#e1f3f5;color:#13485b')
        setup.addWidget(self.info)
        self.grid=table(setup,['Ô/λ','Bước mm','Ô dự báo','RAM GiB','VRAM GiB','Giây','Giới hạn'])
        self.grid.setMaximumHeight(175)
        self.chart=FigureCanvasQTAgg(Figure(figsize=(8,1.5),tight_layout=True))
        self.chart.setMinimumHeight(120)
        setup.addWidget(self.chart,1)
        setup.addWidget(QLabel('Nhập cả khoảng không trong miền X/Y/Z. Số ô đo = 0 dùng mô hình đồng nhất. GPU chỉ dùng cho dự toán.'))
        local=tab('02   Tinh chỉnh cục bộ')
        local.addWidget(QLabel('Đọc JSON để tìm khe, đường cấp, via và nền. Chọn một dòng và đúng khối đích sau khi kiểm tra tên trong CST.'))
        self.detail=table(local,['Chi tiết','Kích thước mm','Bước đề xuất mm','Kiểm tra'])
        h=row(local)
        self.solid=QComboBox()
        self.solid.setEditable(True)
        h.addWidget(self.solid,1)
        self.region_step=number(.000001,10000.,.1)
        h.addWidget(self.region_step)
        self.detail.currentCellChanged.connect(self.pick)
        self.button(h,'Thêm vùng',self.region)
        self.button(h,'Bỏ vùng chọn',lambda:self.regions.removeRow(self.regions.currentRow()))
        self.button(h,'Gợi ý khối',self.suggest)
        self.regions=table(local,['Component:Solid','Bước mm'])
        local.addWidget(QLabel('Dán History cục bộ tin cậy của CST, thay tên khối bằng {solid} và bước mm bằng {step}. Luôn xem lệnh trước khi chạy.'))
        self.template=QPlainTextEdit()
        local.addWidget(self.template)
        self.button(local,'Xem lệnh CST',self.history)
        conv=tab('03   Hội tụ')
        h=row(conv)
        self.tols={}
        for label,(k,v) in zip(LABELS,am.DEFAULT.items()):
            check=QCheckBox(label)
            check.setChecked(k=='s')
            w=number(0.,100000.,v)
            h.addWidget(check)
            h.addWidget(w)
            self.tols[k]=(check,w)
        h=row(conv)
        self.unit=QComboBox()
        self.unit.addItems(['GHz','MHz','kHz','Hz'])
        h.addWidget(QLabel('Đơn vị CST'))
        h.addWidget(self.unit)
        self.button(h,'Thêm CST / Touchstone / CSV',self.import_run)
        self.button(h,'Gain / η',self.edit)
        self.button(h,'Bỏ mức chọn',self.remove)
        self.button(h,'So sánh',self.analyze)
        self.button(h,'Xuất JSON',self.export)
        self.results=table(conv,['Mức','f₀ GHz','BW MHz','Gain dBi','η %']+LABELS+['Kết luận'])
        self.canvas=FigureCanvasQTAgg(Figure(figsize=(7,2.4),tight_layout=True))
        conv.addWidget(self.canvas)
        self.summary=QLabel('Thêm lần lượt từ lưới thưa đến mịn. Chỉ tiêu đã chọn thiếu dữ liệu sẽ không đạt.')
        conv.addWidget(self.summary)
        hist=tab('04   History CST')
        self.code=QPlainTextEdit()
        self.code.setReadOnly(True)
        hist.addWidget(self.code)
        self.button(hist,'Xuất History .txt',self.export_code)
        foot=row(box)
        self.target=QLabel()
        foot.addWidget(self.target,1)
        self.auto=QCheckBox('Tự tăng mức đến khi đạt')
        foot.addWidget(self.auto)
        self.button(foot,'Áp dụng và đo lưới',lambda:self.start(False))
        self.button(foot,'Chạy hội tụ CST',lambda:self.start(True))
        self.log=QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(105)
        self.log.setStyleSheet('background:#102b3c;color:#e1f4f5;padding:5px')
        lay.addWidget(self.log)
        self.tabs.currentChanged.connect(self.refresh)
        self.preview()
        last=getattr(self.c,'last_build',None)
        if last and last[0] is self.c.project:
            try: self.use(last[1])
            except Exception as e: self.say(str(e))
        self.say('Đo lưới sẽ thay đổi History. Chạy hội tụ ghi kết quả vào dự án đích. Hãy sử dụng bản sao.')

    def button(self,layout,label,fn):
        b=QPushButton(label)
        b.setAutoDefault(False)
        b.clicked.connect(lambda _:self.call(fn))
        layout.addWidget(b)

    def call(self,fn):
        try: fn()
        except Exception as exc:
            self.say(str(exc))
            QMessageBox.warning(self,'UAD Mesh',str(exc))

    def say(self,s):
        self.log.appendPlainText(str(s))

    def refresh(self,i):
        if i==1: self.call(self.details)
        if i==3: self.call(self.show_code)

    def plan(self):
        return am.Plan(kind=self.kind.currentText(),gpu=self.gpu.isChecked(),
                       **{k:v.value() for k,v in self.fields.items()}).check()

    def choose(self,i):
        name=self.preset.itemText(i)
        if name in am.PRESETS:
            for k,v in zip(('density','passes','divisions'),am.PRESETS[name]):
                self.fields[k].setValue(v)
            self.preset.setCurrentText(name)
            self.fields['reference'].setValue(0)
            self.call(self.preview)

    def hardware(self):
        s=resources.collect(self.c.connection.install_dir)
        if s.ram_available_gib is None: raise ValueError('Chưa đọc được RAM.')
        free=max([g.free_gib or 0 for g in s.gpus]+[0])
        self.fields['ram'].setValue(s.ram_available_gib*.8)
        self.fields['vram'].setValue(free*.8)
        self.say('Đã dùng 80% bộ nhớ trống. VRAM lấy từ GPU có nhiều bộ nhớ trống nhất.')
        self.preview()

    def preview(self):
        p=self.plan()
        if p.effective(p.density)>100:
            raise ValueError('Bước tối đa yêu cầu trên 100 ô/λ. Tăng Max hoặc kiểm tra Fmax.')
        self.grid.setRowCount(0)
        for d in p.levels():
            r=p.prediction(d)
            add(self.grid,[d,r['step'],r['cells'],r['ram'],r['vram'],r['seconds'],r['reason'] or 'Trong mức'])
        self.chart.figure.clear()
        left,right=self.chart.figure.subplots(1,2)
        data=[p.prediction(d) for d in p.levels()]
        pos=np.arange(len(data))
        left.bar(pos,[r['ram'] for r in data],color='#136579',label='RAM')
        if p.gpu:
            left.bar(pos,[r['vram'] for r in data],width=.45,color='#e89a45',label='VRAM')
        left.legend(fontsize=7)
        left.set_ylabel('GiB')
        right.plot(pos,[r['seconds'] for r in data],marker='o',color='#136579')
        right.set_ylabel('Giây')
        for ax in (left,right):
            ax.set_xticks(pos,[str(r['density'])+' ô/λ' for r in data],fontsize=8)
            ax.grid(axis='y',alpha=.2)
        self.chart.draw_idle()
        allowed=[k for k,(v,_,_) in am.PRESETS.items() if not p.prediction(v)['reason']]
        suggested=allowed[-1] if allowed else 'không có'
        self.info.setText(f'Gợi ý mức đầu tối đa • {suggested}    |    Trần ước tính theo ngân sách • {p.recommend() or "không có mức phù hợp"} ô/λ    |    Bước min là ngưỡng kiểm tra. Max có thể tăng mật độ. Dự báo chưa tính chi tiết cục bộ.')
        self.target.setText('Đích • '+str(self.c.project_path or 'Chọn dự án tại Simulation Control Center'))

    def design(self):
        name=QFileDialog.getOpenFileName(self,'Thiết kế UAD',str(self.root),'JSON (*.json)')[0]
        if name: self.use(control.build(name))

    def use(self,job):
        f,er,self.features,names=am.inspect(job)
        self.fields['fmax'].setValue(f)
        self.fields['er'].setValue(er)
        self.fields['reference'].setValue(0)
        self.solid.clear()
        self.solid.addItems(names)
        self.regions.setRowCount(0)
        self.preview()
        self.details()
        self.say(f'Đã đọc Fmax và εr • {len(self.features)} chi tiết. Nhập lại miền X/Y/Z. Dự án đích vẫn giữ nguyên.')

    def details(self):
        p=self.plan()
        self.detail.setRowCount(0)
        for k,v in self.features:
            step=min(p.xmax,v/p.divisions)
            add(self.detail,[k,v,step,'Dưới min' if step<p.xmin else 'Cần tinh chỉnh' if step<p.step(p.density) else 'Đủ theo dự báo'])

    def pick(self,i,*args):
        if i>=0 and self.detail.item(i,2):
            self.region_step.setValue(float(self.detail.item(i,2).text()))

    def region(self):
        n=self.solid.currentText().strip()
        if not n or any(v[0]==n for v in self.local()): raise ValueError('Thiếu hoặc trùng tên khối.')
        add(self.regions,[n,str(self.region_step.value())])

    def suggest(self):
        import re
        p=self.plan()
        i=self.detail.currentRow()
        if i<0: raise ValueError('Chọn một kích thước trước.')
        step=self.size_value(i,p)
        existing=dict(self.local())
        for j in range(self.solid.count()):
            n=self.solid.itemText(j)
            if re.search(r':(feed|patch|trace|line|input|output|via|u[0-9]+_|e[0-9]+_b)',n,re.I) and n not in existing:
                add(self.regions,[n,str(step)])
        self.say('Đã chọn sơ bộ theo tên khối. Bỏ các khối không liên quan trước khi áp dụng.')

    def size_value(self,i,p):
        return min(p.xmax,self.features[i][1]/p.divisions)

    def local(self):
        return [(self.regions.item(i,0).text(),float(self.regions.item(i,1).text())) for i in range(self.regions.rowCount())]

    def extra(self):
        return am.local_code(self.template.toPlainText(),self.local(),self.plan())

    def show_code(self):
        self.code.clear()
        p=self.plan()
        self.code.setPlainText('\n\n'.join(f"' Mức {d} ô/λ\n"+p.code(d)+'\n'+self.extra() for d in p.levels()))

    def history(self):
        self.show_code()
        self.tabs.setCurrentIndex(3)

    def export_code(self):
        self.show_code()
        name=QFileDialog.getSaveFileName(self,'History',str(self.root/'history.txt'),'Text (*.txt)')[0]
        if name: Path(name).write_text(self.code.toPlainText(),encoding='utf8')

    def save(self):
        name=QFileDialog.getSaveFileName(self,'Cấu hình',str(self.root/'mesh191.json'),'JSON (*.json)')[0]
        if name: control.write(name,dict(plan=asdict(self.plan()),regions=self.local(),tolerance=self.tolerance()))

    def restore(self):
        name=QFileDialog.getOpenFileName(self,'Cấu hình',str(self.root),'JSON (*.json)')[0]
        if not name: return
        data=json.loads(Path(name).read_text(encoding='utf-8-sig'))
        p=am.Plan(**data['plan']).check()
        self.kind.setCurrentText(p.kind)
        self.gpu.setChecked(p.gpu)
        for k,w in self.fields.items(): w.setValue(getattr(p,k))
        self.preset.setCurrentText('Custom')
        self.regions.setRowCount(0)
        self.template.clear()
        for n,v in data['regions']: add(self.regions,[n,str(float(v))])
        for k,(b,w) in self.tols.items():
            b.setChecked(k in data['tolerance'])
            w.setValue(data['tolerance'].get(k,am.DEFAULT[k]))
        self.preview()
        self.say('Đã nạp cấu hình. Dán lại History nếu dùng vùng cục bộ.')

    def tolerance(self):
        t={k:w.value() for k,(b,w) in self.tols.items() if b.isChecked()}
        if not t: raise ValueError('Chọn ít nhất một chỉ tiêu hội tụ.')
        return t

    def import_run(self):
        name=QFileDialog.getOpenFileName(self,'Thêm mức mịn hơn',str(self.root),'S (*.cst *.CST *.s*p *.S*P *.ts *.csv)')[0]
        if not name: return
        sweep=am.load(name,self.unit.currentText())
        if self.runs:
            if any(Path(x.source).resolve()==Path(name).resolve() for _,x in self.runs):
                raise ValueError('Tệp đã được thêm. Dùng một tệp riêng cho từng mức.')
            am.compare(self.runs[-1][1],sweep,self.tolerance())
        self.runs.append((Path(name).name,sweep))
        self.analyze()

    def remove(self):
        i=self.results.currentRow()
        if i>=0:
            self.runs.pop(i)
            self.analyze()

    def metrics(self,sweep,only=False):
        for key,title,lo,hi in [('gain','Gain dBi',-300.,300.),('efficiency','Hiệu suất %',0.,100.)]:
            if only and not self.tols[key][0].isChecked(): continue
            value,ok=QInputDialog.getDouble(self,'Cùng tần số và cùng định nghĩa',title,getattr(sweep,key) or 0,lo,hi,5)
            if ok: setattr(sweep,key,value)

    def edit(self):
        i=self.results.currentRow()
        if i<0: raise ValueError('Chọn một mức.')
        self.metrics(self.runs[i][1])
        self.analyze()

    def analyze(self):
        t=self.tolerance()
        self.results.setRowCount(0)
        self.canvas.figure.clear()
        ax=self.canvas.figure.subplots()
        rows=[]
        for i,(label,s) in enumerate(self.runs):
            m=s.summary()
            c=am.compare(self.runs[i-1][1],s,t) if i else {}
            rows.append(dict(level=label,source=s.source,**m,**c))
            add(self.results,[label,m['f0'],None if m['bw'] is None else m['bw']*1000,m['gain'],m['efficiency']]+
                [c.get('delta',{}).get(k) for k in am.DEFAULT]+['Gốc' if not i else 'Đạt' if c['passed'] else 'Chưa đạt'])
            self.results.item(i,0).setToolTip(s.source)
            ax.plot(s.f,20*np.log10(np.maximum(abs(s.s['1,1']),1e-12)),label=label)
        ax.axhline(-10,color='gray',ls=':')
        ax.set(xlabel='GHz',ylabel='S11 (dB)')
        ax.grid(alpha=.2)
        if rows: ax.legend(fontsize=8,ncol=3)
        self.canvas.draw_idle()
        passing=next((r['level'] for r in rows[1:] if r['passed']),None)
        self.summary.setText('Mức đầu tiên đạt so với mức liền trước • '+str(passing or 'chưa có')+'    |    ΔS lớn nhất trên tất cả các trace. BW theo S11 ≤ −10 dB.')
        return dict(tolerance=t,levels=rows,first_pass=passing)

    def export(self):
        name=QFileDialog.getSaveFileName(self,'Hội tụ',str(self.root/'convergence.json'),'JSON (*.json)')[0]
        if name: control.write(name,self.analyze())

    def reject(self):
        if not self.busy: super().reject()

    def closeEvent(self,event):
        if self.busy: event.ignore()
        else: super().closeEvent(event)

    def start(self,solve):
        if self.busy: return
        p=self.plan()
        self.preview()
        self.measured=None
        extra=self.extra()
        if not self.c.connection.connected or self.c.project is None or not self.c.project_path or not Path(self.c.project_path).is_file():
            raise ValueError('Mở và lưu dự án tại Simulation Control Center trước.')
        target=self.c.project_path
        project=self.c.project
        settings=control.inspect_project(project)
        if settings['running'] is True or (solve and not settings['run_solver']):
            raise RuntimeError('Solver đang chạy hoặc API không khả dụng.')
        if ((settings['solver']=='HF Time Domain' and p.kind=='Tet') or
            settings['solver'] in ('HF Asymptotic','HF Integral Equation')):
            raise ValueError('Kiểm tra tương thích loại lưới với solver đang chọn.')
        levels=list(p.levels())
        if not solve: levels=levels[:1]
        if solve:
            self.tolerance()
            if len(levels)<2: raise ValueError('Chọn từ 2 mức để chạy hội tụ.')
        if self.center and (not self.center.can_close() or self.center.queue.enabled):
            raise RuntimeError('Chờ lượt hiện tại và dừng hàng đợi.')
        commands=[p.code(d) for d in levels]
        if extra:
            self.history()
            if QMessageBox.question(self,'Xác minh History','Bạn đã kiểm tra toàn bộ lệnh cục bộ và tin cậy nguồn VBA?',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes: return
        question=(f'{target}\n{p.kind} • {levels} ô/λ • Solver hiện tại {settings["solver"] or "chưa rõ"}\n'
                 'Xác nhận solver, đơn vị, chế độ GPU và loại lưới tương thích trong CST. Dùng bản sao.\n'
                 'CST sẽ cập nhật History. Giới hạn ô kiểm tra SAU khi tạo mesh.\n')
        question+=('Chạy đồng bộ, lưu đè kết quả dự án và thay bảng so sánh hiện tại?' if solve else 'Cập nhật và đo mức đầu, chưa lưu dự án?')
        if QMessageBox.question(self,'CST 2024',question,QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes: return
        folder=self.root/'.uad_compute'/'mesh191'/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        folder.mkdir(parents=True)
        control.write(folder/'request.json',dict(project=str(target),plan=asdict(p),commands=commands,local=extra))
        self.say(folder)
        if solve:
            self.runs.clear()
            self.tabs.setCurrentIndex(2)
            self.analyze()
        self.busy=True
        self.body.setEnabled(False)
        last=0
        try:
            for i,d in enumerate(levels,1):
                if self.c.project is not project or self.c.project_path!=target: raise RuntimeError('Dự án đích thay đổi.')
                pred=p.prediction(d)
                if last:
                    projected=p.budget(int(np.ceil(last*(d/levels[i-2])**3)))
                    if projected['reason']:
                        self.say('Dừng theo số ô đo ở lượt trước • '+projected['reason'])
                        break
                if pred['reason']:
                    self.say(f"Dừng trước mức {d} • dự báo {pred['reason']}")
                    break
                self.say(f'Đang tạo lưới {d} ô/λ…')
                self.log.repaint()
                r=am.apply(self.c,folder,p,d,i,extra)
                self.measured=r['cells']
                self.say(f"{self.measured:,} ô • RAM dự toán {r['ram']:.2f} GiB • {r['seconds']:.1f} s")
                if r['reason']: raise RuntimeError('Không chạy solver • '+r['reason'])
                if not solve: break
                if self.measured<=last: raise RuntimeError('Số ô không tăng. Kiểm tra History và loại mesh trong CST.')
                last=self.measured
                profile=control.Profile(min_ram=0)
                control.execute(self.c,profile,[],folder/str(i))
                sweep=am.load(target,self.unit.currentText())
                out=folder/f'level_{i:02d}_{d}.csv'
                sweep.source=str(out)
                sweep.save(out)
                self.metrics(sweep,True)
                sweep.save(out)
                self.runs.append((str(d),sweep))
                report=self.analyze()
                control.write(folder/'convergence.json',report)
                if report['first_pass']:
                    self.say('Đạt tiêu chí ở '+str(d)+' ô/λ.')
                    break
                if i==len(levels):
                    self.say('Hết mức cho phép, chưa đạt tiêu chí.')
                elif not self.auto.isChecked() and QMessageBox.question(self,'Lượt tiếp theo','Tiếp tục tăng mật độ lưới?',QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:
                    break
        finally:
            self.busy=False
            self.body.setEnabled(True)
