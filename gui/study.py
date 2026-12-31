"""Parametric Study Pro. The CST session belongs to a separate worker process."""
import json
import sys
from pathlib import Path
import numpy as np
from PySide6.QtCore import Qt,QProcess,QUrl,QLockFile
from PySide6.QtGui import QDesktopServices,QColor
from PySide6.QtWidgets import (QDialog,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,
    QTableWidget,QTableWidgetItem,QLineEdit,QCheckBox,QTabWidget,QFileDialog,QMessageBox,
    QPlainTextEdit,QProgressBar,QSplitter,QHeaderView)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg,NavigationToolbar2QT
from gui.mesh_designer import number,row
from simulation import study as st,control
from simulation.advanced_mesh import load as load_trace

ROOT=Path(__file__).resolve().parents[1]
COLUMNS=['name','target','unit','base','low','high','step','custom','formula']
TITLES=['Khóa','Biến','Đích CST / JSON','Đơn vị','Gốc','Min','Max','Step','Custom','Công thức']
PLOTS=['Nhiều đường S11','Nhiều đường S21','Heatmap','Surface 3D','Scatter','Correlation','Độ nhạy']


def combo(h,items):
    w=QComboBox()
    w.addItems(items)
    h.addWidget(w)
    return w


def spin(h,title,a,b,v):
    h.addWidget(QLabel(title))
    w=number(a,b,v)
    h.addWidget(w)
    return w


def check(h,title,on=False):
    w=QCheckBox(title)
    w.setChecked(on)
    h.addWidget(w)
    return w


def table(h):
    t=QTableWidget()
    t.setSelectionBehavior(QTableWidget.SelectRows)
    t.setAlternatingRowColors(True)
    t.setEditTriggers(QTableWidget.NoEditTriggers)
    h.addWidget(t)
    return t


def fmt(x):
    return '—' if x is None else f'{x:.6g}' if isinstance(x,float) else str(x)


def fill(t,headers,rows):
    t.clear()
    t.setColumnCount(len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.setRowCount(len(rows))
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            item=QTableWidgetItem(fmt(v))
            if str(v) in ('solved','cached','error','blocked'):
                item.setForeground(QColor('#0a7857' if v in ('solved','cached') else '#b64130'))
            t.setItem(i,j,item)
    t.resizeColumnsToContents()


class Study(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.base=Path(host.project_dir).resolve()/'studies194'
        self.base.mkdir(parents=True,exist_ok=True)
        self.root=None
        self.source=None
        self.rows=[]
        self.cfg=None
        self.setWindowTitle('UAD 1.9.4  •  Parametric Study Pro')
        self.setWindowFlag(Qt.WindowMaximizeButtonHint)
        self.resize(1260,820)
        layout=QVBoxLayout(self)
        h=row(layout)
        title=QLabel('PARAMETRIC STUDY PRO   /   1.9.4')
        title.setStyleSheet('font-size:18px;font-weight:bold;color:#185b76')
        h.addWidget(title)
        h.addStretch()
        self.sources=QWidget()
        bar=QHBoxLayout(self.sources)
        bar.setContentsMargins(0,0,0,0)
        h.addWidget(self.sources)
        def btn(h,label,fn):
            b=QPushButton(label)
            b.setAutoDefault(False)
            b.clicked.connect(lambda _:self.safe(fn))
            h.addWidget(b)
            return b
        btn(bar,'Mẫu LC',self.demo)
        btn(bar,'Đọc UAD JSON',self.open_json)
        btn(bar,'Đọc biến CST',self.open_cst)
        btn(bar,'Mở nghiên cứu',self.choose)
        self.info=QLabel()
        self.info.setStyleSheet('background:#e0f1f5;color:#0f4660;padding:7px')
        self.info.setWordWrap(True)
        layout.addWidget(self.info)
        self.tabs=QTabWidget()
        layout.addWidget(self.tabs,1)
        def tab(name):
            page=QWidget()
            self.tabs.addTab(page,name)
            return QVBoxLayout(page)
        setup=tab('01   Tham số')
        h=row(setup)
        self.backend=combo(h,['RF • tính mạch LC','UAD JSON → CST','Dự án CST'])
        self.method=combo(h,st.MODES)
        self.method.setCurrentText('Grid')
        self.n=spin(h,'Mẫu',1,st.MAX,20)
        self.seed=spin(h,'Seed',0,2147483647,194)
        self.freq=spin(h,'GHz đo',.000001,10000.,2.)
        self.unit=combo(h,['GHz','MHz','kHz','Hz'])
        self.unit.setToolTip('Đơn vị tần số gốc trong CST')
        self.hint=QLabel()
        self.hint.setWordWrap(True)
        setup.addWidget(self.hint)
        self.method.currentTextChanged.connect(self.method_hint)
        self.method_hint(self.method.currentText())
        self.params=QTableWidget(0,len(TITLES))
        self.params.setHorizontalHeaderLabels(TITLES)
        self.params.setSelectionBehavior(QTableWidget.SelectRows)
        self.params.setAlternatingRowColors(True)
        for i,w in enumerate([50,140,180,75,95,92,92,86,120,125]): self.params.setColumnWidth(i,w)
        self.params.horizontalHeader().setStretchLastSection(True)
        setup.addWidget(self.params,1)
        h=row(setup)
        btn(h,'Thêm biến',lambda:self.add(st.variable('var'+str(self.params.rowCount()+1),1,locked=False)))
        btn(h,'Bỏ dòng',self.remove)
        btn(h,'Ghi giá trị vào CST…',lambda:self.direct(False))
        btn(h,'Xóa biến CST…',lambda:self.direct(True))
        btn(h,'Xem tổ hợp',self.preview)
        btn(h,'Lưu nghiên cứu',self.save)
        self.rules=QPlainTextEdit()
        self.rules.setPlaceholderText('Ràng buộc • mỗi dòng một phép so sánh, ví dụ W > 2*gap. Công thức nhập vào cột cuối, bỏ khóa để dùng.')
        self.rules.setMaximumHeight(70)
        setup.addWidget(self.rules)
        h=row(setup)
        self.reuse=check(h,'Dùng cache',True)
        self.quota=spin(h,'MiB',0,50000,256)
        self.cache_label=QLabel()
        h.addWidget(self.cache_label)
        btn(h,'Dọn theo hạn mức',self.trim)
        self.stop_error=check(h,'Dừng khi lỗi',True)
        self.gpu=check(h,'GPU • TD')
        self.far=check(h,'Đọc Gain / η từ CST')
        h=row(setup)
        h.addWidget(QLabel('Phiên bản solver / mesh / vật liệu ngoài'))
        self.tag=QLineEdit('CST 2024 • cấu hình theo nguồn')
        h.addWidget(self.tag,1)
        self.pol=combo(h,['+45','-45','0','90'])
        self.az=spin(h,'φ AZ °',-360.,360.,0.)
        self.preview_tab=tab('02   Kế hoạch')
        self.plan_table=table(self.preview_tab)
        self.results=tab('03   Kết quả')
        self.grid=table(self.results)
        h=row(self.results)
        btn(h,'Thêm FFS cho lượt chọn',self.import_ffs)
        btn(h,'Thư mục lượt chọn',self.browse_case)
        btn(h,'Xuất bảng CSV',self.export)
        btn(h,'Phân tích',lambda:self.tabs.setCurrentIndex(3))
        analysis=tab('04   Đồ thị và độ nhạy')
        h=row(analysis)
        self.plot_type=combo(h,PLOTS)
        self.metric_box=combo(h,st.METRICS)
        h.addWidget(QLabel('X'))
        self.axis_x=combo(h,[])
        h.addWidget(QLabel('Y'))
        self.axis_y=combo(h,[])
        btn(h,'Vẽ',self.plot)
        btn(h,'PNG',self.png)
        btn(h,'CSV độ nhạy',self.export_rank)
        self.canvas=FigureCanvasQTAgg(Figure(figsize=(9,4),tight_layout=True))
        analysis.addWidget(NavigationToolbar2QT(self.canvas,self))
        analysis.addWidget(self.canvas,1)
        self.rank=table(analysis)
        self.rank.setMaximumHeight(145)
        self.explain=QLabel('Xếp theo |Spearman| trên các cấu hình duy nhất. Tương quan không xác định quan hệ nhân quả.')
        self.explain.setWordWrap(True)
        analysis.addWidget(self.explain)
        self.tabs.currentChanged.connect(lambda i:self.safe(self.plot) if i==3 and self.rows else None)
        self.plot_type.activated.connect(lambda _:self.safe(self.plot))
        self.metric_box.activated.connect(lambda _:self.safe(self.plot))
        h=row(layout)
        self.start_button=btn(h,'Chạy nghiên cứu mới',lambda:self.start(False))
        self.start_button.setStyleSheet('background:#0b6876;color:white;padding:8px;font-weight:bold')
        self.more=btn(h,'Tiếp tục bản đã lưu',lambda:self.start(True))
        self.pause=btn(h,'Dừng sau lượt này',self.request_pause)
        self.progress=QProgressBar()
        h.addWidget(self.progress,1)
        btn(h,'Mở thư mục',lambda:self.browse(self.root or self.base))
        self.log=QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumHeight(90)
        self.log.setMaximumBlockCount(200)
        self.log.setStyleSheet('background:#112d40;color:#e2f5f9;padding:6px')
        layout.addWidget(self.log)
        self.proc=QProcess(self)
        self.proc.setProcessChannelMode(QProcess.MergedChannels)
        self.proc.readyReadStandardOutput.connect(self.read_output)
        self.proc.finished.connect(self.finish)
        self.proc.errorOccurred.connect(self.process_error)
        self.busy(False)
        self.demo()

    def method_hint(self,mode):
        hints={'Grid':'Tích các mức Min → Max theo Step. Cột Custom có ưu tiên nếu đã nhập.',
               'Linear':'Một biến độc lập • Min → Max theo Step.',
               'Log':'Một biến dương • chia theo log với số Mẫu đã chọn.',
               'Custom':'Một biến • nhập cột Custom, ví dụ 1.2, 1.5, 2.0.',
               'Random':'Lấy mẫu đều ngẫu nhiên theo Min và Max. Seed cố định để lặp lại.',
               'Latin Hypercube':'Lấy một điểm trong mỗi khoảng phân tầng của từng biến.',
               'DOE':'Thí nghiệm hai mức Min / Max toàn phần và một điểm tâm.',
               'OFAT':'Giữ các biến còn lại ở giá trị gốc, thay từng biến theo Step hoặc Custom.'}
        self.hint.setText(hints[mode]+'  •  Khóa = giữ giá trị gốc.')
        self.n.setEnabled(mode in ('Random','Log','Latin Hypercube'))
        self.seed.setEnabled(mode in ('Random','Latin Hypercube'))

    def safe(self,fn):
        try: fn()
        except Exception as exc:
            self.say(str(exc))
            QMessageBox.warning(self,'Parametric Study Pro',str(exc))

    def say(self,s): self.log.appendPlainText(str(s))

    def add(self,v):
        i=self.params.rowCount()
        self.params.insertRow(i)
        first=QTableWidgetItem()
        first.setFlags(first.flags() & ~Qt.ItemIsEditable)
        first.setCheckState(Qt.Checked if v['locked'] else Qt.Unchecked)
        self.params.setItem(i,0,first)
        for j,k in enumerate(COLUMNS,1):
            x=v[k]
            self.params.setItem(i,j,QTableWidgetItem(format(x,'.15g') if isinstance(x,float) else str(x)))

    def remove(self):
        for i in sorted({c.row() for c in self.params.selectedIndexes()},reverse=True): self.params.removeRow(i)

    def variables(self):
        data=[]
        for i in range(self.params.rowCount()):
            v={k:self.params.item(i,j).text().strip() for j,k in enumerate(COLUMNS,1)}
            for k in ('base','low','high','step'): v[k]=st.scalar(v[k])
            v['locked']=self.params.item(i,0).checkState()==Qt.Checked
            data.append(v)
        return data

    def reset(self,source,variables,index,label):
        self.tabs.setCurrentIndex(0)
        self.root=None
        self.cfg=None
        self.source=source
        self.rows=[]
        self.rules.clear()
        self.backend.setCurrentIndex(index)
        self.info.setText(label)
        self.params.setRowCount(0)
        for v in variables: self.add(v)
        self.grid.setRowCount(0)
        self.plan_table.setRowCount(0)
        self.canvas.figure.clear()
        self.canvas.draw_idle()
        self.rank.setRowCount(0)
        self.progress.setValue(0)
        self.more.setEnabled(False)

    def demo(self):
        path=ROOT/'assets/demo/rf187/lowpass/rf.json'
        d=json.loads(path.read_text(encoding='utf8'))
        vars_=[st.variable('L1',3.3,'design.rows.0.1','nH',False),
               st.variable('C1',2.7,'design.rows.1.1','pF',False),
               st.variable('L2',3.3,'design.rows.2.1','nH',False)]
        vars_[2]['formula']='L1'
        self.reset(d,vars_,0,'LC thông thấp • Grid 5 × 5 • L2 = L1 • Mô phỏng mạch cục bộ, không cần CST')
        self.method.setCurrentText('Grid')
        self.gpu.setChecked(False)
        self.far.setChecked(False)
        self.freq.setValue(2.)
        self.rules.setPlainText('L1 > 0\nC1 > 0')
        self.metric_box.setCurrentText('S21_dB')
        self.plot_type.setCurrentText('Heatmap')

    def open_json(self):
        name=QFileDialog.getOpenFileName(self,'Thiết kế',str(self.host.project_dir),'JSON (*.json)')[0]
        if name:
            d=json.loads(Path(name).read_text(encoding='utf-8-sig'))
            variables=st.inputs(d)
            self.reset(d,variables,0 if d.get('format')=='uad-rf-187' else 1,name+' • Bỏ khóa các biến độc lập. Đơn vị theo dữ liệu nguồn.')
            self.unit.setCurrentText('GHz')
            self.freq.setValue(d.get('parameters',{}).get('frequency_ghz',self.freq.value()))
            self.plot_type.setCurrentIndex(0)
            self.metric_box.setCurrentText('S11min_dB')

    def active(self):
        c=self.host.controller
        if c.project is None or not c.project_path or not Path(c.project_path).is_file():
            raise ValueError('Chọn dự án CST đã lưu trong Simulation Control Center.')
        return c

    def open_cst(self):
        c=self.active()
        values=st.cst_inputs(c.project,self.base)
        self.reset(Path(c.project_path),values,2,str(c.project_path)+' • Chỉ đọc biến số. Lưu CST trước khi tạo nghiên cứu.')
        self.plot_type.setCurrentIndex(0)
        self.metric_box.setCurrentText('S11min_dB')
        if not values: self.say('Không đọc được biến số. Có thể khai báo thủ công đúng tên biến CST.')

    def direct(self,delete):
        c=self.active()
        if self.backend.currentIndex()!=2 or not isinstance(self.source,Path) or self.source.resolve()!=Path(c.project_path).resolve():
            raise ValueError('Đọc biến CST từ dự án đích trước khi sửa trực tiếp.')
        ids=sorted({x.row() for x in self.params.selectedIndexes()})
        variables=self.variables()
        selected=[variables[i] for i in ids]
        if not selected or any(v['locked'] or v['formula'] for v in selected):
            raise ValueError('Chọn dòng số không khóa, không có công thức.')
        vals={v['target']:v['base'] for v in selected}
        if len(vals)!=len(selected): raise ValueError('Đích bị trùng.')
        action='Xóa '+str(list(vals)) if delete else 'Ghi giá trị gốc '+str(vals)
        if QMessageBox.question(self,'Thay đổi mô hình',f'{c.project_path}\n{action}\nRebuild trực tiếp trên dự án này? Kiểm tra trên bản sao trước.',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes:
            st.modify(c.project,{} if delete else vals,list(vals) if delete else [])
            self.say('Đã gửi lệnh. Kiểm tra, lưu trong CST và đọc lại biến trước khi quét.')

    def config(self):
        idx=self.backend.currentIndex()
        if (idx==2)!=isinstance(self.source,Path): raise ValueError('Chọn đúng nguồn JSON hoặc CST.')
        if idx==0 and self.source.get('format')!='uad-rf-187': raise ValueError('Chọn JSON mạch RF ladder.')
        if idx==0 and (self.gpu.isChecked() or self.far.isChecked()): raise ValueError('Bỏ GPU và Gain CST khi tính mạch LC.')
        cfg=dict(variables=self.variables(),backend=['RF','UAD','CST'][idx],method=self.method.currentText(),
                 samples=self.n.value(),seed=self.seed.value(),rules=self.rules.toPlainText(),reuse=self.reuse.isChecked(),
                 quota=self.quota.value(),stop_error=self.stop_error.isChecked(),
                 settings=dict(GHz=self.freq.value(),unit=self.unit.currentText(),tag=self.tag.text(),gpu=self.gpu.isChecked(),
                               far=self.far.isChecked(),pol=float(self.pol.currentText()),az=self.az.value()))
        if idx!=2:
            for v in cfg['variables']: st.lookup(self.source,v['target'])
        return cfg

    def preview(self):
        cfg=self.config()
        plan=st.cases(cfg)
        names=[v['name'] for v in cfg['variables'] if not v['locked']]
        fill(self.plan_table,['Lượt',*names,'Loại bởi'],[[p['id'],*[p['values'][k] for k in names],p['blocked']] for p in plan[:500]])
        self.tabs.setCurrentIndex(1)
        self.say(f"{len(plan)} tổ hợp • {sum(not r['blocked'] for r in plan)} hợp lệ • hiển thị tối đa 500.")

    def save(self):
        cfg=self.config()
        self.root=st.create(self.base,cfg,self.source)
        self.cfg=st.read(self.root)
        self.info.setText(str(self.root))
        self.plan_table.setRowCount(0)
        self.more.setEnabled(True)
        self.refresh()
        self.say('Đã lưu bản chụp • '+str(self.root))

    def choose(self):
        name=QFileDialog.getOpenFileName(self,'Mở study.json',str(self.base),'Nghiên cứu (study.json)')[0]
        if not name: return
        root=Path(name).parent
        c=st.read(root)
        src=root/c['file']
        if c['backend']!='CST': src=json.loads(src.read_text(encoding='utf8'))
        self.reset(src,c['variables'],['RF','UAD','CST'].index(c['backend']),str(root))
        self.cfg,self.root=c,root
        self.method.setCurrentText(c['method'])
        self.rules.setPlainText(c['rules'])
        self.n.setValue(c['samples'])
        self.seed.setValue(c['seed'])
        self.quota.setValue(c['quota'])
        self.stop_error.setChecked(c['stop_error'])
        self.reuse.setChecked(c['reuse'])
        s=c['settings']
        self.freq.setValue(s['GHz'])
        self.unit.setCurrentText(s['unit'])
        self.tag.setText(s['tag'])
        self.gpu.setChecked(s['gpu'])
        self.far.setChecked(s['far'])
        self.pol.setCurrentText(f"{s['pol']:+g}" if s['pol'] else '0')
        self.az.setValue(s['az'])
        self.more.setEnabled(True)
        plan=st.points(self.root,c)
        names=[v['name'] for v in c['variables'] if not v['locked']]
        fill(self.plan_table,['Lượt',*names,'Loại bởi'],[[p['id'],*[p['values'][k] for k in names],p['blocked']] for p in plan[:500]])
        self.refresh()
        self.tabs.setCurrentIndex(2)

    def busy(self,on):
        self.sources.setEnabled(not on)
        self.tabs.setTabEnabled(0,not on)
        self.tabs.setTabEnabled(3,not on)
        self.tabs.widget(2).setEnabled(not on)
        self.pause.setEnabled(on)
        self.start_button.setEnabled(not on)
        self.more.setEnabled(not on and self.root is not None)
        if not on: self.cache_info()

    def start(self,resume):
        if self.proc.state()!=QProcess.NotRunning: return
        cfg=st.read(self.root) if resume else self.config()
        plan=st.points(self.root,cfg) if resume else st.cases(cfg)
        valid=sum(not p['blocked'] for p in plan)
        if not valid: raise ValueError('Tất cả tổ hợp đều vi phạm ràng buộc.')
        if cfg['backend']!='RF':
            if QMessageBox.question(self,'CST 2024',f'Tối đa {valid} lượt trên các bản sao, phiên CST riêng. Kiểm tra nguồn, dung lượng, license và thiết lập solver. Chỉ tiếp tục nếu không có lượt CST cũ đang chạy. Đồng ý?',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes: return
        if not resume: self.save()
        else:
            self.say('Tiếp tục theo study.json đã lưu. Chỉnh sửa chưa lưu không áp dụng.')
            self.cfg=cfg
        (self.root/'pause').unlink(missing_ok=True)
        self.tabs.setCurrentIndex(2)
        self.busy(True)
        self.proc.setWorkingDirectory(str(ROOT))
        self.proc.start(sys.executable,['-u','-m','simulation.study',str(self.root)])

    def read_output(self):
        while self.proc.canReadLine():
            line=bytes(self.proc.readLine()).decode('utf8',errors='replace').strip()
            self.say(line)
            if line.startswith('UAD194 ') and len(line.split())>=3 and line.split()[1].isdigit():
                idx=int(line.split()[1])
                self.progress.setValue(idx)
                if idx<=10: self.safe(self.refresh)

    def request_pause(self):
        (self.root/'pause').touch()
        self.say('Chờ lượt hiện tại hoàn tất rồi dừng.')

    def finish(self,code,*args):
        self.read_output()
        self.busy(False)
        self.safe(self.refresh)
        self.say('Lỗi tiến trình • xem nhật ký' if code else 'Tiến trình kết thúc. Kiểm tra số ca hoàn tất và cột lỗi.')

    def process_error(self,*args):
        if self.proc.state()==QProcess.NotRunning: self.busy(False)
        self.say(self.proc.errorString())

    def cache_info(self):
        sizes=[p.stat().st_size for p in st.cache_files(self.base/'cache194') if p.exists()]
        self.cache_label.setText(f'{len(sizes)} mục • {sum(sizes)/2**20:.2f} MiB')

    def trim(self):
        lock=QLockFile(str(self.base/'study194.lock'))
        if not lock.tryLock(0): raise ValueError('Có lượt đang chạy.')
        try:
            if QMessageBox.question(self,'Cache','Xóa các mục cache cũ nhất đến hạn mức? Giữ nguyên hồ sơ từng nghiên cứu.',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes:
                st.trim(self.base/'cache194',self.quota.value())
        finally: lock.unlock()
        self.cache_info()

    def reject(self):
        if self.proc.state()==QProcess.NotRunning: super().reject()
        else: self.request_pause()

    def closeEvent(self,event):
        if self.proc.state()!=QProcess.NotRunning:
            self.request_pause()
            event.ignore()
        else: super().closeEvent(event)

    def refresh(self):
        self.rows=st.completed(self.root)
        self.names=[v['name'] for v in self.cfg['variables'] if not v['locked']]
        self.axes=[v['name'] for v in self.cfg['variables'] if not v['locked'] and not v['formula']]
        fill(self.grid,['Lượt','Trạng thái','Giây',*self.names,*st.METRICS,'Ghi chú'],
             [[r['id'],r['state'],r['seconds'],*[r['values'][k] for k in self.names],
               *[r['metrics'].get(k) for k in st.METRICS],r['note']] for r in self.rows])
        for w in (self.axis_x,self.axis_y):
            w.clear()
            w.addItems(self.axes)
        if len(self.axes)>1: self.axis_y.setCurrentIndex(1)
        self.progress.setMaximum(len(st.points(self.root,self.cfg)))
        self.progress.setValue(len(self.rows))
        self.progress.setFormat('%v/%m  •  '+str(sum(r['state']=='error' for r in self.rows))+' lỗi')
        if self.rows: self.grid.selectRow(len(self.rows)-1)

    def selected(self):
        i=self.grid.currentRow()
        if i<0 or i>=len(self.rows): raise ValueError('Chọn một lượt.')
        return self.rows[i]

    def browse(self,folder):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))

    def browse_case(self):
        r=self.selected()
        self.browse(self.root/r.get('folder',''))

    def import_ffs(self):
        r=self.selected()
        if not r.get('trace'): raise ValueError('Chọn một lượt đã giải.')
        name=QFileDialog.getOpenFileName(self,'FFS cho lượt đã chọn',str(self.root),'FFS (*.ffs *.FFS)')[0]
        if not name: return
        s=self.cfg['settings']
        metrics=st.far_metrics(name,s['GHz'],s['pol'],s['az'])
        if QMessageBox.question(self,'Cập nhật','Xác nhận đúng lượt '+str(r['id'])+' và đúng phân cực. Thay Gain, HPBW, hiệu suất trong báo cáo?',QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes: return
        r['metrics'].update(metrics)
        r['note']='FFS • '+name
        control.write(self.root/f"result_{r['id']:04d}.json",r)
        self.refresh()
        self.grid.selectRow(self.rows.index(r))

    def export(self):
        if not self.rows: raise ValueError('Chưa có kết quả.')
        path=QFileDialog.getSaveFileName(self,'Bảng kết quả',str(self.root/'study.csv'),'CSV (*.csv)')[0]
        if path: st.export(path,self.rows,self.names)

    def ranking(self):
        return st.sensitivity(self.rows,self.axes,self.metric_box.currentText())

    def export_rank(self):
        from radiation.analysis import save_csv
        if not self.rows: return
        path=QFileDialog.getSaveFileName(self,'Độ nhạy',str(self.root/'sensitivity.csv'),'CSV (*.csv)')[0]
        if path: save_csv(path,[dict(metric=self.metric_box.currentText(),**r) for r in self.ranking()])

    def png(self):
        if not self.rows: return
        path=QFileDialog.getSaveFileName(self,'Biểu đồ',str(self.root/'chart.png'),'PNG (*.png)')[0]
        if path: self.canvas.figure.savefig(path,dpi=160)

    def plot(self):
        if not self.rows: return
        fig=self.canvas.figure
        fig.clear()
        k=self.metric_box.currentText()
        i=self.plot_type.currentIndex()
        a=self.axis_x.currentText()
        b=self.axis_y.currentText()
        ranks=self.ranking()
        fill(self.rank,['Biến','Pearson','Spearman','Độ dốc / đơn vị','N'],
             [[r[t] for t in ('name','pearson','spearman','slope','n')] for r in ranks])
        self.explain.setText((f"Liên hệ đơn điệu mạnh nhất với {k} • {ranks[0]['name']}. " if ranks else 'Chưa đủ biến thiên để xếp hạng. ')+
                             'Xếp theo |Spearman|. Các cấu hình trùng tính một lần. Kiểm tra thêm quan hệ phi tuyến và tương tác.')
        ax=fig.add_subplot(111,projection='3d' if i==3 else None)
        valid=list({r['key']:r for r in self.rows if r['metrics'].get(k) is not None}.values())
        if i<2:
            selected=[self.rows[j.row()] for j in self.grid.selectionModel().selectedRows()]
            subset=selected if len(selected)>1 else self.rows
            count=0
            for r in subset:
                if 'trace' not in r: continue
                trace=load_trace(self.root/r['trace'])
                key=('1,1','2,1')[i]
                if key not in trace.s: continue
                ax.plot(trace.f,20*np.log10(np.maximum(abs(trace.s[key]),1e-15)),label=str(r['id']))
                count+=1
                if count>=20: break
            ax.set(xlabel='GHz',ylabel=['S11 (dB)','S21 (dB)'][i],title=f'{count} đường • chọn nhiều dòng ở Kết quả để lọc (tối đa 20)')
            if count: ax.legend(ncol=5,fontsize=8)
        elif not valid: ax.set_title('Không có dữ liệu cho '+k)
        elif i in (2,3,4):
            u,v,z=np.array([[r['values'][a],r['values'][b],r['metrics'][k]] for r in valid]).T
            if i==4:
                ax.scatter(u,z,c=v,cmap='viridis')
                ax.set(xlabel=a,ylabel=k)
            elif a==b: ax.set_title('Chọn hai biến độc lập khác nhau.')
            else:
                pairs,idx=np.unique(np.stack([u,v],axis=1),axis=0,return_inverse=True)
                avg=np.bincount(idx,weights=z)/np.bincount(idx)
                x,y=pairs.T
                if i==2:
                    if len(np.unique(x))*len(np.unique(y))<=max(4*len(avg),100):
                        xs,ys=np.unique(x),np.unique(y)
                        grid=np.full((len(ys),len(xs)),np.nan)
                        grid[np.searchsorted(ys,y),np.searchsorted(xs,x)]=avg
                        chart=ax.pcolormesh(xs,ys,grid,shading='nearest',cmap='viridis')
                    else: chart=ax.scatter(x,y,c=avg,marker='s',cmap='viridis')
                elif np.linalg.matrix_rank(pairs-pairs.mean(0))>=2:
                    chart=ax.plot_trisurf(x,y,avg,cmap='viridis',linewidth=.25,edgecolor='white')
                    ax.set_zlabel(k)
                else: chart=ax.scatter(x,y,avg,c=avg)
                fig.colorbar(chart,ax=ax,label=k)
                ax.set(xlabel=a,ylabel=b,title='Trung bình theo cặp X, Y • '+k)
        elif i==5:
            labels=self.axes+[k]
            data=np.array([[r['values'][key] for key in self.axes]+[r['metrics'][k]] for r in valid])
            if len(data)<2: ax.set_title('Cần thêm dữ liệu.')
            else:
                with np.errstate(invalid='ignore',divide='ignore'): corr=np.corrcoef(data.T)
                image=ax.imshow(corr,vmin=-1,vmax=1,cmap='RdBu_r')
                fig.colorbar(image,ax=ax,label='Pearson')
                ax.set_xticks(range(len(labels)),labels,rotation=25,ha='right')
                ax.set_yticks(range(len(labels)),labels)
                if len(labels)<=10:
                    for (j,l),val in np.ndenumerate(corr):
                        if np.isfinite(val): ax.text(l,j,f'{val:.2f}',ha='center',va='center',color='white' if abs(val)>.6 else 'black')
        else:
            ax.barh([r['name'] for r in ranks],[r['spearman'] for r in ranks],color='#126f80')
            ax.invert_yaxis()
            ax.set(xlim=(-1,1),xlabel='Spearman',title=k)
        if i in (0,1,4,6): ax.grid(alpha=.2)
        self.canvas.draw_idle()
