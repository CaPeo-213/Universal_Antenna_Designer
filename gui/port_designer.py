"""Port, excitation and boundary editor. GUI state stays local until submission."""
import csv
from pathlib import Path
from datetime import datetime
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QGridLayout,QLabel,
    QPushButton,QComboBox,QTableWidget,QTableWidgetItem,QCheckBox,QLineEdit,QTabWidget,
    QWidget,QFileDialog,QMessageBox,QPlainTextEdit,QHeaderView,QSplitter,QDialogButtonBox)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from simulation import ports as m,control
from gui.mesh_designer import row,number
from cst_engine.pdf_generation import submit


def combo(items,active=None):
    w=QComboBox()
    w.addItems(items)
    if active is not None: w.setCurrentText(active)
    return w


def button(layout,title,fn):
    b=QPushButton(title)
    b.setAutoDefault(False)
    b.clicked.connect(lambda _:fn())
    layout.addWidget(b)
    return b


class Editor(QDialog):
    def __init__(self,parent,p):
        super().__init__(parent)
        self.setWindowTitle('Hình học cổng  •  mm')
        self.port=p
        layout=QVBoxLayout(self)
        h=row(layout)
        self.kind=combo(m.TYPES,p.kind)
        self.side=combo(m.AXES,p.side)
        h.addWidget(self.kind)
        h.addWidget(QLabel('Hướng'))
        h.addWidget(self.side)
        self.tip=QLabel()
        self.tip.setWordWrap(True)
        layout.addWidget(self.tip)
        grid=QGridLayout()
        layout.addLayout(grid)
        self.ends=[]
        for i,v in enumerate([p.a,p.b]):
            grid.addWidget(QLabel('AB'[i]),i,0)
            inputs=[]
            for j,x in enumerate(v):
                w=number(-1e7,1e7,x)
                w.setDecimals(10)
                w.setValue(x)
                grid.addWidget(QLabel('XYZ'[j]),i,j*2+1)
                grid.addWidget(w,i,j*2+2)
                inputs.append(w)
            self.ends.append(inputs)
        self.fields={}
        for i,(key,title,lo,hi) in enumerate([('w','W / r trong',.000001,1e6),('h','H / r ngoài',.000001,1e6),
                ('ref','Reference plane',-1e6,1e6),('modes','Số mode',1,64),('remove','De-embed mm',-1e6,1e6),('er','ε hiệu dụng',1.,1e4)]):
            w=number(lo,hi,getattr(p,key))
            self.fields[key]=w
            grid.addWidget(QLabel(title),2+i//2,3*(i%2))
            grid.addWidget(w,2+i//2,3*(i%2)+1,1,2)
        h=row(layout)
        self.metals=[s for s in parent.items if s.metal]
        self.faces=combo([s.name for s in self.metals])
        self.faces.setMaximumWidth(320)
        self.upper=combo(['Mặt đầu','Mặt cuối'])
        h.addWidget(self.faces)
        h.addWidget(self.upper)
        button(h,'Đặt A',lambda:self.face(0))
        button(h,'Đặt B',lambda:self.face(1))
        button(h,'Đảo A/B',self.swap)
        layout.addWidget(QLabel('De-embed và ε hiệu dụng chỉ áp dụng khi xử lý mạng S. Reference plane được gửi tới CST cho cổng dẫn sóng.'))
        buttons=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        self.kind.currentTextChanged.connect(self.update_kind)
        self.update_kind(p.kind)

    def update_kind(self,k):
        self.tip.setText({
            'Waveguide':'A là tâm mặt chữ nhật. W, H theo hai trục còn lại theo thứ tự XYZ.',
            'Multi-mode':'A là tâm mặt. Đặt kích thước W, H và số mode ≥ 2.',
            'Coaxial Feed':'A và B là tâm hai đầu đồng trục theo hướng chọn. Pin PEC bán kính W, vỏ PEC bán kính trong H, dày 0,1 mm. Cổng xuyên tâm tại A.',
            'Floquet':'Đặt Zmin hoặc Zmax, số mode và chọn Unit Cell trong thẻ Biên. CST dùng toàn mặt.',
            'Differential':'Một cổng rời đặt giữa hai dây A và B. Để kích thích hai cổng ngược pha, chọn Differential trong danh sách kích thích.',
            'Discrete':'Đặt hai đầu A và B theo chiều từ mass đến tín hiệu.'}[k])
        for key,w in self.fields.items():
            w.setEnabled(key in ('er','remove') or (key=='ref' and k in ('Multi-mode','Waveguide')) or
                         (key in ('w','h') and k in ('Coaxial Feed','Multi-mode','Waveguide')) or
                         (key=='modes' and k in ('Multi-mode','Floquet')))
        if not self.fields['ref'].isEnabled(): self.fields['ref'].setValue(0)
        if not self.fields['modes'].isEnabled(): self.fields['modes'].setValue(1)
        elif k=='Multi-mode' and self.fields['modes'].value()<2: self.fields['modes'].setValue(2)

    def face(self,i):
        if not self.metals: return
        try:
            xyz=self.metals[self.faces.currentIndex()].face(self.upper.currentIndex())
            for w,x in zip(self.ends[i],xyz): w.setValue(x)
        except Exception as e: QMessageBox.warning(self,'Mặt',str(e))

    def swap(self):
        for a,b in zip(*self.ends):
            x=a.value()
            a.setValue(b.value())
            b.setValue(x)
        self.side.setCurrentIndex(self.side.currentIndex()^1)

    def result_port(self):
        a,b=[tuple(w.value() for w in group) for group in self.ends]
        return m.replace(self.port,a=a,b=b,kind=self.kind.currentText(),side=self.side.currentText(),
                         **{k:w.value() for k,w in self.fields.items()})


class Designer(QDialog):
    def __init__(self,host,parent=None):
        super().__init__(parent or host)
        self.host=host
        self.c=host.controller
        self.root=Path(host.project_dir)
        self.job=None
        self.items=[]
        self.ports=[]
        self.setWindowTitle('UAD 1.9.4   •   Advanced Port & Boundary')
        self.setWindowFlag(Qt.WindowMaximizeButtonHint)
        self.resize(1260,800)
        lay=QVBoxLayout(self)
        top=row(lay)
        title=QLabel('PORT & BOUNDARY    /    CST 2024')
        title.setStyleSheet('color:#145b74;font-size:18px;font-weight:bold')
        top.addWidget(title)
        top.addStretch()
        def btn(h,t,fn):
            return button(h,t,lambda:self.call(fn))
        btn(top,'Mẫu 1×8',lambda:self.load_model(Path(__file__).resolve().parents[1]/'assets/demo/fit1871/1x8/array.json'))
        btn(top,'Đọc thiết kế UAD',self.design)
        btn(top,'Nạp cấu hình',self.restore)
        btn(top,'Lưu cấu hình',self.save)
        self.tabs=QTabWidget()
        lay.addWidget(self.tabs,1)
        def tab(name):
            page=QWidget()
            self.tabs.addTab(page,name)
            return QVBoxLayout(page)
        main=tab('01   Cổng và kích thích')
        h=row(main)
        self.drive=combo(m.DRIVES)
        self.single=number(1,256,1)
        self.group=QLineEdit('P45')
        self.group.setMaximumWidth(100)
        self.znew=number(.01,1e6,50)
        for label,w in [('Kích thích',self.drive),('Single • số',self.single),('Nhóm',self.group),('Z xuất Ω',self.znew)]:
            h.addWidget(QLabel(label))
            h.addWidget(w)
        btn(h,'Chỉ bật dòng chọn',self.select)
        btn(h,'Bật tất cả',lambda:self.enable(None))
        split=QSplitter()
        main.addWidget(split,1)
        self.grid=QTableWidget(0,8)
        self.grid.setHorizontalHeaderLabels(['Bật','Tên','Loại','Ω','Nhóm','Biên độ','Pha °','Hướng'])
        self.grid.setSelectionBehavior(QTableWidget.SelectRows)
        self.grid.setAlternatingRowColors(True)
        for i,v in enumerate([42,105,113,72,83,88,74,66]): self.grid.setColumnWidth(i,v)
        self.grid.horizontalHeader().setStretchLastSection(True)
        split.addWidget(self.grid)
        self.canvas=FigureCanvasQTAgg(Figure(figsize=(4,4),tight_layout=True))
        split.addWidget(self.canvas)
        split.setSizes([760,440])
        h=row(main)
        btn(h,'Thêm',self.add)
        btn(h,'Sửa XYZ / mặt',self.edit)
        btn(h,'Xóa dòng',self.delete)
        btn(h,'Đặt tên P1…Pn',self.rename)
        btn(h,'Nhóm P45',lambda:self.choose('P45'))
        btn(h,'Nhóm M45',lambda:self.choose('M45'))
        btn(h,'Cập nhật đồ thị',self.verify)
        main.addWidget(QLabel('Số cổng = số dòng. All / Selected / Single / Port Group chạy độc lập. Simultaneous và Differential tổng hợp bằng ma trận S.'))
        self.grid.cellDoubleClicked.connect(lambda i,j:self.call(self.edit) if j in (2,7) else None)
        wall=tab('02   Biên và airbox')
        h=row(wall)
        btn(h,'Open Add Space',lambda:self.preset(False))
        btn(h,'Unit Cell XY',lambda:self.preset(True))
        self.manual=QCheckBox('Đặt khoảng trống thủ công trên mặt Open')
        h.addWidget(self.manual)
        g=QGridLayout()
        wall.addLayout(g)
        self.walls=[]
        self.space=[]
        self.sym=[]
        for j,name in enumerate(['Mặt','Điều kiện biên','Khoảng trống mm','Đối xứng qua tâm']):
            g.addWidget(QLabel(name),0,j)
        for i,n in enumerate(m.AXES):
            self.walls.append(combo(m.WALLS))
            self.space.append(number(0.,1e6,0))
            for j,w in enumerate([QLabel(n),self.walls[i],self.space[i]]): g.addWidget(w,i+1,j)
            if i%2==0:
                self.sym.append(combo(['none','electric','magnetic']))
                g.addWidget(self.sym[-1],i+1,3,2,1)
        wall.addWidget(QLabel('expanded open = Open Add Space tự động. Để đặt airbox riêng, chọn open và bật khoảng trống thủ công.'))
        wall.addStretch()
        hist=tab('03   Kiểm tra và History')
        self.code=QPlainTextEdit()
        self.code.setReadOnly(True)
        hist.addWidget(self.code)
        h=row(hist)
        btn(h,'Xuất gói History',self.export)
        btn(h,'Áp dụng biên',lambda:self.apply(True))
        btn(h,'Áp dụng kích thích độc lập',lambda:self.apply(False))
        btn(h,'Thêm cổng vào mô hình trống cổng',self.append)
        btn(h,'Chạy độc lập CST',self.independent)
        h=row(lay)
        btn(h,'Kiểm tra',self.verify)
        btn(h,'Xem History',self.preview)
        btn(h,'Xử lý Touchstone',self.network)
        btn(h,'Dựng dự án CST mới',self.create)
        self.log=QPlainTextEdit()
        self.log.setMaximumHeight(115)
        self.log.setReadOnly(True)
        self.log.setStyleSheet('background:#0e2839;color:#d8f0f5;padding:6px')
        lay.addWidget(self.log)
        self.fill(m.Setup([m.Port()]))
        last=getattr(self.c,'last_build',None)
        if last and last[0] is self.c.project:
            self.call(lambda:self.use(last[1]))
        self.say('Đọc thiết kế để kiểm tra hình học. Dự án đích • '+str(self.c.project_path or 'chưa mở'))

    def call(self,fn):
        try: fn()
        except Exception as e:
            self.say(str(e))
            QMessageBox.warning(self,'UAD 1.9.4',str(e))

    def say(self,s): self.log.appendPlainText(str(s))

    def fill(self,s):
        self.ports=list(s.ports)
        self.drive.setCurrentText(s.drive)
        self.single.setValue(s.single)
        self.group.setText(s.group)
        self.znew.setValue(s.znew)
        self.manual.setChecked(s.manual_space)
        for w,v in zip(self.space,s.space): w.setValue(v)
        for w,v in zip(self.walls+self.sym,s.walls+s.symmetry): w.setCurrentText(v)
        self.render()

    def render(self):
        self.grid.setRowCount(0)
        for i,p in enumerate(self.ports):
            self.grid.insertRow(i)
            for j,val in enumerate(['',p.name,p.kind,p.z,p.group,p.amp,p.phase,p.side]):
                item=QTableWidgetItem(str(val))
                if j in (0,2,7): item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                if j==0: item.setCheckState(Qt.Checked if p.enabled else Qt.Unchecked)
                self.grid.setItem(i,j,item)
        if self.ports: self.grid.selectRow(0)
        self.draw()

    def sync(self):
        for i,p in enumerate(self.ports):
            def value(j): return self.grid.item(i,j).text().strip()
            self.ports[i]=m.replace(p,name=value(1),z=float(value(3)),group=value(4),amp=float(value(5)),phase=float(value(6)),
                                    enabled=self.grid.item(i,0).checkState()==Qt.Checked)

    def plan(self):
        self.sync()
        return m.Setup(self.ports,[w.currentText() for w in self.walls],[w.value() for w in self.space],
                       [w.currentText() for w in self.sym],self.drive.currentText(),self.single.value(),
                       self.group.text().strip(),self.znew.value(),self.manual.isChecked()).check()

    def draw(self,a=None):
        self.canvas.figure.clear()
        ax=self.canvas.figure.add_subplot(111,projection='3d')
        for i,p in enumerate(self.ports):
            c='#aaa' if not (p.enabled if a is None else a[i]) else ('#dc7628' if p.group=='M45' else '#007e88')
            if p.kind in ('Waveguide','Multi-mode'):
                coords=np.array(p.area())
                u,v=[j for j in range(3) if j!=m.AXES.index(p.side)//2]
                ring=np.tile(coords[:,0],(5,1))
                ring[[1,2],u]=coords[u,1]
                ring[[2,3],v]=coords[v,1]
                ax.plot(*ring.T,color=c)
            else:
                ax.plot(*zip(p.a,p.b),color=c,marker='o',markersize=3)
            ax.text(*p.a,str(i+1),color=c)
        ax.set(xlabel='X mm',ylabel='Y mm',zlabel='Z mm',title='Cổng • tọa độ mô hình')
        self.canvas.draw_idle()

    def choose(self,g):
        self.group.setText(g)
        self.drive.setCurrentText('Port Group')
        self.verify()

    def enable(self,ids):
        for i in range(len(self.ports)):
            self.grid.item(i,0).setCheckState(Qt.Checked if ids is None or i in ids else Qt.Unchecked)
        self.drive.setCurrentText('All' if ids is None else 'Selected')
        self.verify()

    def select(self):
        ids={x.row() for x in self.grid.selectedIndexes()}
        if ids: self.enable(ids)

    def add(self):
        self.sync()
        p=m.Port(name=f'P{len(self.ports)+1}')
        d=Editor(self,p)
        if d.exec():
            self.ports.append(d.result_port())
            self.render()
            self.grid.selectRow(len(self.ports)-1)

    def edit(self):
        self.sync()
        i=self.grid.currentRow()
        if i<0: return
        d=Editor(self,self.ports[i])
        if d.exec():
            self.ports[i]=d.result_port()
            self.render()
            self.grid.selectRow(i)

    def delete(self):
        self.sync()
        for i in sorted({x.row() for x in self.grid.selectedIndexes()},reverse=True): self.ports.pop(i)
        self.render()

    def rename(self):
        for i in range(len(self.ports)): self.grid.item(i,1).setText(f'P{i+1}')

    def preset(self,unit):
        self.manual.setChecked(False)
        for i,w in enumerate(self.walls):
            w.setCurrentText(('unit cell' if i<4 else 'open') if unit else 'expanded open')
        for w in self.sym: w.setCurrentIndex(0)

    def use(self,job):
        s=m.Setup.settings(job.record['port_setup_192']) if 'port_setup_192' in job.record else m.imported(job)
        job=getattr(job,'original_192',job)
        self.job=job
        self.items=m.solids(job)
        self.fill(s)
        self.say(f'Đã đọc {len(s.ports)} cổng • {len(self.items)} khối. Kiểm tra lại sau khi cắt hoặc gộp.')
        self.verify()

    def load_model(self,path): self.use(control.build(path))

    def design(self):
        path=QFileDialog.getOpenFileName(self,'Thiết kế',str(self.root),'JSON (*.json)')[0]
        if path: self.load_model(path)

    def restore(self):
        path=QFileDialog.getOpenFileName(self,'Cấu hình',str(self.root),'JSON (*.json)')[0]
        if path:
            self.fill(m.Setup.load(path))
            self.say('Đã thay cấu hình, giữ nguyên hình học nguồn và dự án CST đích.')
            self.verify()

    def save(self):
        s=self.plan()
        path=QFileDialog.getSaveFileName(self,'Lưu',str(self.root/'ports.json'),'JSON (*.json)')[0]
        if path: s.save(path)

    def verify(self):
        self.code.clear()
        s=self.plan()
        a=s.weights()
        self.draw(a)
        self.say('Cổng kích thích • '+', '.join(str(i+1) for i in np.flatnonzero(a)))
        notes=m.audit(s,self.items)
        self.say('\n'.join(notes) if notes else 'Đạt kiểm tra sơ bộ trên hình học UAD. Kiểm tra tiếp trong CST.')
        blocks=m.history(s)
        self.code.setPlainText('\n\n'.join("' "+title+'\n'+code for title,code in blocks)+
            "\n\n' Các cấu hình kích thích độc lập, áp dụng từng khối riêng\n"+
            '\n\n'.join(code for _,code in m.excitation(s)))
        return s

    def preview(self):
        self.verify()
        self.tabs.setCurrentIndex(2)

    def export(self):
        s=self.verify()
        dest=QFileDialog.getExistingDirectory(self,'Thư mục xuất',str(self.root))
        if not dest: return
        root=Path(dest)/('ports_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
        root.mkdir()
        s.save(root/'ports.json')
        (root/'geometry.txt').write_text('\n'.join(v for _,v in m.history(s)),encoding='utf8')
        for n,v in m.excitation(s): (root/f'excite_{n}.txt').write_text(v,encoding='utf8')
        with (root/'weights.csv').open('w',newline='',encoding='utf8') as f:
            out=csv.writer(f)
            out.writerow(['port','name','group','amplitude','phase_deg'])
            for i,(p,w) in enumerate(zip(s.ports,s.weights()),1):
                out.writerow([i,p.name,p.group,abs(w),np.angle(w,deg=True)])
        self.say(root)

    def confirm(self,what):
        if not self.c.connection.connected or self.c.project is None or not self.c.project_path:
            raise ValueError('Chọn dự án CST đã lưu trước.')
        if control.inspect_project(self.c.project)['running'] is True: raise RuntimeError('Solver đang bận.')
        return QMessageBox.question(self,'History',f'{self.c.project_path}\n{what}\nKiểm tra đúng mô hình và cảnh báo. Tiếp tục thay đổi History trên bản sao?',
            QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes

    def send(self,blocks):
        for name,body in blocks:
            if self.c.execute_vba('UAD 192 '+name,body) is False: raise RuntimeError('CST từ chối '+name)
            self.say('Đã gửi • '+name)
        self.say('Kiểm tra History và lưu trong CST. Chưa chạy solver.')

    def append(self):
        s=self.verify()
        if getattr(self.c,'last_build',None) and self.c.last_build[0] is self.c.project:
            import re
            if any(re.search(r'With\s+(?:Port|DiscretePort|FloquetPort)\b',v,re.I) for _,v in self.c.last_build[1].steps):
                raise ValueError('Dự án UAD đã có cổng. Dùng Dựng dự án CST mới.')
        if control.inspect_project(self.c.project)['ports']:
            raise ValueError('CST báo đã có cổng.')
        if self.confirm('Xác nhận dự án ĐANG KHÔNG CÓ CỔNG. Thêm cổng và cập nhật biên.'):
            self.send(m.history(s))

    def apply(self,wall):
        s=self.verify()
        blocks=[('Boundary',m.boundary(s))] if wall else m.excitation(s)
        if not blocks: raise ValueError('Thiết lập kích thích Floquet trong CST.')
        if len(blocks)>1:
            from PySide6.QtWidgets import QInputDialog
            key,ok=QInputDialog.getItem(self,'Kích thích độc lập','Chọn cổng trong nhóm để chạy tiếp', [v[0] for v in blocks],0,False)
            if not ok: return
            blocks=[(key,dict(blocks)[key])]
        if self.confirm('Biên và đối xứng' if wall else 'Kích thích độc lập • '+blocks[0][0]): self.send(blocks)

    def create(self):
        s=self.verify()
        if self.job is None: raise ValueError('Đọc thiết kế UAD trước.')
        if not self.c.connection.connected: raise ValueError('Kết nối CST trước.')
        name=QFileDialog.getSaveFileName(self,'Dự án mới',str(self.root/'Ports192.cst'),'CST (*.cst)')[0]
        if not name: return
        msg='Dựng lại từ hình học UAD đã đọc. Kiểm tra cảnh báo và History trước khi chạy solver.'
        if len(m.excitation(s))>1 or s.drive in ('Simultaneous','Differential'):
            msg+='\nCST sẽ dùng All để thu ma trận S. Tách nhóm hoặc tổng hợp pha trong phần xử lý mạng.'
        if QMessageBox.question(self,'CST',msg,QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes: return
        job=m.rebuild(self.job,s)
        def record(folder,data):
            path=Path(folder)/(datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.json')
            control.write(path,data)
            return path
        r=submit(self.host.vba_engine,job,name,self.root/'ports192',save_record=record)
        self.say(r['warning'] or 'Đã lưu '+str(r['project']))
        self.host.sync()

    def independent(self):
        s=self.verify()
        if s.drive in ('Differential','Simultaneous'):
            raise ValueError('Chọn All để chạy đủ ma trận S, sau đó xử lý Touchstone.')
        keys=', '.join(k for k,_ in m.excitation(s))
        if not self.confirm('Chạy solver đồng bộ và lưu đè kết quả trên bản sao. Kích thích • '+keys+
                            '. Xác nhận cổng và số thứ tự hiện có trong CST đúng như bảng. Thao tác chỉ đổi kích thích.'):
            return
        folder=self.root/'ports192'/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        self.say(folder)
        self.log.repaint()
        n=m.independent(self.c,s,folder)
        self.say(f'Đã nhận kết quả {n} lượt. Xem CSV và kiểm tra hội tụ trong CST.')

    def network(self):
        from results.mimo import touchstone
        from results.multiport import write_snp
        from gui.multiport import Analyzer
        s=self.verify()
        path=QFileDialog.getOpenFileName(self,'Mạng S 1–32 cổng',str(self.root),'Touchstone (*.s*p *.S*P *.ts)')[0]
        if not path: return
        if Path(path).suffix.lower()=='.s1p':
            from skrf.io.touchstone import Touchstone
            from types import SimpleNamespace
            t=Touchstone(str(path))
            z=np.asarray(t.z0).flat[0]
            if t.parameter.lower()!='s' or not np.allclose(t.z0,z.real) or z.real<=0:
                raise ValueError('Cần dữ liệu S chuẩn hóa theo Z thực cố định.')
            net=SimpleNamespace(n=1,f=t.f/1e9,s=t.s,z=z.real)
        else:
            net=touchstone(path)
        out,a,b=m.process(net,s)
        folder=self.root/'ports192'/datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        folder.mkdir(parents=True)
        write_snp(out,folder/f'network.s{out.n}p')
        s.save(folder/'ports.json')
        with (folder/'waves.csv').open('w',newline='',encoding='utf8') as fp:
            rows=csv.writer(fp)
            rows.writerow(['GHz','case','port','a_real','a_imag','b_real','b_imag'])
            for i,f in enumerate(out.f):
                for j in range(a.shape[1]):
                    for k in range(out.n):
                        rows.writerow([f,j+1,k+1,a[k,j].real,a[k,j].imag,b[i,k,j].real,b[i,k,j].imag])
        self.say('Kết quả sóng a,b và mạng đã hiệu chỉnh • '+str(folder))
        if out.n==1: return
        d=Analyzer(self.host)
        d.load(out)
        d.exec()
        d.deleteLater()
