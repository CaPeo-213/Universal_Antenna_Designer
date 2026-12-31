from pathlib import Path
from datetime import datetime
import csv
import json
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QFormLayout,QLabel,
    QPushButton,QDoubleSpinBox,QComboBox,QMessageBox,QFileDialog,QTabWidget)
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from gui.qt_canvas import PreviewCanvas
from antennas.dual import Dual
from antennas.arrays.output import save_record
from results.dual import pair
from cst_engine.pdf_generation import submit


class Designer(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4   •   Anten phân cực kép")
        self.resize(1150,780)
        outer=QVBoxLayout(self)
        title=QLabel("  DUAL POL    /    P1  +45°     •     P2  −45°      |      Trục chính +Z")
        title.setStyleSheet("background:#134c63;color:white;padding:10px;font-weight:bold")
        outer.addWidget(title)
        row=QHBoxLayout()
        outer.addLayout(row,1)
        form=QFormLayout()
        row.addLayout(form)
        self.kind=QComboBox()
        self.kind.addItems(["Cross Dipole","Dual Patch"])
        form.addRow("Mẫu",self.kind)
        self.fields={}
        for k,label in zip(list(vars(Dual()))[1:],["F min (GHz)","F₀ (GHz)","F max (GHz)","Cạnh reflector (mm)","Vách (mm, 0 tắt)","Độ cao tâm (mm)","Tỉ lệ chiều dài","εr","Độ dày đế (mm)","tan δ","Lệch cấp / cạnh","Z cổng (Ω)","Tải balun (Ω)","ε hiệu dụng đường dây"]):
            w=QDoubleSpinBox()
            w.setDecimals(5)
            w.setRange(0,10000)
            w.setValue(getattr(Dual(),k))
            w.setSingleStep(.01 if w.value()<1 else .1)
            self.fields[k]=w
            form.addRow(label,w)
            w.valueChanged.connect(self.preview)
        from gui.rf_materials import PCB
        self.materials=PCB(form,self.fields,self.preview,"PEC",{"reflector_metal":("Reflector","PEC")})
        self.tabs=QTabWidget()
        row.addWidget(self.tabs,1)
        self.view=PreviewCanvas(Figure(layout="constrained"))
        self.plot=PreviewCanvas(Figure(layout="constrained"))
        self.tabs.addTab(self.view,"Mô hình 3D")
        self.tabs.addTab(self.plot,"Trường xa XZ • FFS")
        self.info=QLabel()
        self.info.setWordWrap(True)
        outer.addWidget(self.info)
        self.status=QLabel()
        self.status.setWordWrap(True)
        outer.addWidget(self.status)
        bar=QHBoxLayout()
        outer.addLayout(bar)
        def button(name,fn):
            b=QPushButton(name)
            b.setAutoDefault(False)
            b.clicked.connect(lambda:self.call(fn))
            bar.addWidget(b)
            return b
        button("Mở JSON",self.load)
        button("Xuất JSON + VBA",self.export)
        button("Tạo CST",self.generate)
        button("MIMO / Touchstone",self.mimo)
        button("Mở 2 file FFS",self.open_pair)
        self.freq=QComboBox()
        bar.addWidget(self.freq)
        self.freq.currentIndexChanged.connect(self.render)
        self.save=button("Xuất chỉ số CSV",self.csv)
        self.save.setEnabled(False)
        self.kind.currentIndexChanged.connect(self.preview)
        self.preview()

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,"Dual Pol",str(exc))

    def design(self):
        return Dual(bool(self.kind.currentIndex()),**{k:w.value() for k,w in self.fields.items()},**self.materials.values())

    def preview(self,*args):
        d=self.design()
        self.materials.sub.setEnabled(d.patch)
        for k in ['er','h','loss','feed']:
            self.fields[k].setEnabled(d.patch)
        for k in ['lift','load','effective']:
            self.fields[k].setEnabled(not d.patch)
        fig=self.view.figure
        fig.clear()
        try:
            e=d.build()
            ax=fig.add_subplot(projection='3d')
            for i,p in enumerate(e.parts):
                color='#488f84' if p.dielectric else '#dc892a' if i>=len(e.parts)-(1 if d.patch else 4) else '#8597aa'
                ax.add_collection3d(Poly3DCollection(list(p.faces()),facecolors=color,alpha=.85 if color=='#dc892a' else .38,edgecolors='none'))
            for i,ends in enumerate(e.ports):
                ax.plot(*ends.T,color=['#dc3434','#235ac6'][i],marker='o',label=['P45','M45'][i])
            lo,hi=e.bounds
            ax.auto_scale_xyz(*zip(lo,hi))
            ax.set_box_aspect(hi-lo)
            ax.set(xlabel='X (mm)',ylabel='Y (mm)',zlabel='Z (mm)')
            ax.legend()
            msg=d.metal+" • Hai cổng rời • Monitor trường xa tại %g GHz. "%d.f
            if not d.patch:
                msg+="Phối hợp λ/4 cho tải thuần trở • %.2f Ω, %.3f mm. Chưa dựng balun vật lý."%d.match()
            self.info.setText(msg)
        except Exception as exc:
            self.info.setText(str(exc))
        self.view.draw_idle()

    def pick(self,title,ext):
        return QFileDialog.getOpenFileName(self,title,str(self.root),ext)[0]

    def load(self):
        file=self.pick("Chọn dual.json","JSON (*.json)")
        if file:
            raw=json.loads(Path(file).read_text(encoding='utf-8-sig'))
            if raw.get('format')!='dual182':
                raise ValueError("Chọn đúng dual.json.")
            d=Dual(**raw['design'])
            d.build()
            self.kind.setCurrentIndex(int(d.patch))
            for k,w in self.fields.items():
                w.setValue(getattr(d,k))
            self.materials.restore(d)
            self.tabs.setCurrentIndex(0)

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Thư mục cha",str(self.root))
        if folder:
            self.status.setText(str(self.design().export(Path(folder)/datetime.now().strftime('Dual_%Y%m%d_%H%M%S_%f'))))

    def generate(self):
        job=self.design().plan()
        path=QFileDialog.getSaveFileName(self,"Dự án CST mới",str(self.root/'Dual.cst'),"CST (*.cst)")[0]
        if path:
            try:
                out=submit(self.host.vba_engine,job,Path(path),self.root/'dual',self.status.setText,save_record=save_record)
                self.status.setText(out['warning'] or str(out['project']))
            finally:
                self.host.sync()

    def mimo(self):
        from gui.mimo_analysis import Analyzer
        dialog=Analyzer(self.host,2)
        dialog.exec()
        dialog.deleteLater()

    def open_pair(self):
        files=[]
        for name in ['P45','M45']:
            path=self.pick("Chọn trường xa "+name,"CST (*.ffs *.FFS)")
            if not path:
                return
            files.append(path)
        if Path(files[0]).samefile(files[1]):
            raise ValueError("Chọn hai file riêng cho P45 và M45.")
        self.data=pair(*files)
        self.freq.clear()
        for f in self.data:
            self.freq.addItem(f"{f:g} GHz",f)
        self.tabs.setCurrentIndex(1)
        self.save.setEnabled(True)

    def render(self,index):
        if index<0:
            return
        fig=self.plot.figure
        fig.clear()
        for ax,name,(traces,m) in zip(fig.subplots(2,1),['P45','M45'],self.data[self.freq.currentData()]):
            x,c,b=traces
            ax.plot(x,c,label="Co-pol",color="#107979")
            ax.plot(x,b,label="Cross-pol",color="#d98227")
            ax.set(xlim=(-180,180),ylabel="dB tương đối",xlabel="Góc XZ (°)",
                   title=name+"   •   HPBW %.2f°    F/B %.2f dB    XPD 0° %.2f dB"%(m['HPBW_deg'],m['FB_dB'],m['XPD_0_dB']))
            ax.grid(alpha=.2)
            ax.legend()
        self.plot.draw_idle()

    def csv(self):
        path=QFileDialog.getSaveFileName(self,"Xuất bảng",str(self.root/'dual_metrics.csv'),"CSV (*.csv)")[0]
        if path:
            with open(path,'w',newline='',encoding='utf-8-sig') as out:
                w=csv.writer(out)
                w.writerow(['GHz','pol',*next(iter(self.data.values()))[0][1]])
                for f,channels in self.data.items():
                    for name,(_,m) in zip(['P45','M45'],channels):
                        w.writerow([f,name,*m.values()])
            self.status.setText(path)
