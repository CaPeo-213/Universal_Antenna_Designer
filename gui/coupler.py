from datetime import datetime
from pathlib import Path
from dataclasses import asdict
import json
import numpy as np
from PySide6.QtWidgets import (QDialog,QComboBox,QSpinBox,QVBoxLayout,QHBoxLayout,QWidget,QFormLayout,QLabel,
    QScrollArea,QDoubleSpinBox,QPushButton,QTabWidget,QFileDialog,QMessageBox)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from cst_engine.pdf_generation import submit,new_path
from simulation.coupler import Circuit,KINDS,metrics,save
from results.mimo import db,touchstone,cst

LABELS=dict(f="f₀ (GHz)",z="Z cổng (Ω)",er="εr",loss="tan δ",h="Dày đế",t="Dày kim loại",
    lead="Đoạn cổng",margin="Lề PCB",gap="Khe ghép",width="W cổng",arm="W nhánh",length="L nhánh",
    span="Khoảng cách nhánh",delay="Đoạn trễ thêm",resistance="Điện trở (Ω)")


class Designer(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4   •   Coupler & Balun Designer")
        self.resize(1160,770)
        layout=QVBoxLayout(self)
        head=QLabel("  RF    /    COUPLER & BALUN      •      P1 vào    /    P2 và P3 ra      •      Kích thước mm")
        head.setStyleSheet("background:#144c63;color:white;padding:10px;font-weight:bold")
        layout.addWidget(head)
        body=QHBoxLayout()
        layout.addLayout(body,1)
        scroll=QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(330)
        pane=QWidget()
        form=QFormLayout(pane)
        scroll.setWidget(pane)
        body.addWidget(scroll)
        self.fields={}
        self.busy=True
        self.measured=None
        self.kind=QComboBox()
        for k,v in KINDS.items():
            self.kind.addItem(v,k)
        form.addRow("Mẫu",self.kind)
        self.kind.currentIndexChanged.connect(self.refresh)
        from gui.rf_materials import PCB
        for k,label in LABELS.items():
            if k in ('f','lead','width'):
                h=QLabel(dict(f="01   Tần số và vật liệu",lead="02   PCB và cổng",width="03   Tinh chỉnh • 0 = tự tính")[k])
                h.setStyleSheet("background:#e3f0f1;color:#145363;padding:6px;font-weight:bold")
                form.addRow(h)
            w=QDoubleSpinBox()
            w.setDecimals(5)
            w.setRange(0,5000)
            w.setSingleStep(.01 if k in ['h','t','loss'] or k.startswith('w') else 1)
            w.setKeyboardTracking(False)
            w.valueChanged.connect(self.refresh)
            self.fields[k]=w
            form.addRow(label,w)
            if k=='loss':
                self.materials=PCB(form,self.fields,self.refresh)
        self.unit=QComboBox()
        self.unit.addItems(["GHz","MHz","kHz","Hz"])
        form.addRow("Trục CST",self.unit)
        self.run=QSpinBox()
        self.run.setRange(-1,1000000)
        self.run.setValue(-1)
        self.run.setSpecialValueText("Mặc định")
        form.addRow("Run ID",self.run)
        self.tabs=QTabWidget()
        body.addWidget(self.tabs,1)
        self.canvases=[]
        for name in ["PCB và kích thước","Kết quả CST / Touchstone"]:
            canvas=PreviewCanvas(Figure(layout='constrained'))
            self.tabs.addTab(canvas,name)
            self.canvases.append(canvas)
        self.info=QLabel()
        self.info.setWordWrap(True)
        self.info.setStyleSheet("background:#154965;color:white;padding:8px")
        layout.addWidget(self.info)
        self.status=QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        bar=QHBoxLayout()
        layout.addLayout(bar)
        def button(label,fn):
            b=QPushButton(label)
            b.setAutoDefault(False)
            b.clicked.connect(lambda:self.call(fn))
            bar.addWidget(b)
            return b
        button("Mặc định",lambda:self.restore(Circuit(self.kind.currentData())))
        button("Mở thiết kế…",self.open_file)
        button("Đọc .cst / .s3p / .s4p…",self.compare)
        self.save=button("Xuất mẫu…",self.export)
        self.send=button("Dựng trên CST 2024…",self.generate)
        button("Đóng",self.reject)
        self.restore(Circuit())

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,"CouplerBalun",str(exc))

    def restore(self,d):
        self.busy=True
        self.kind.setCurrentIndex(self.kind.findData(d.kind))
        for k,v in asdict(d).items():
            if k in self.fields:
                self.fields[k].setValue(v)
        self.materials.restore(d)
        self.busy=False
        self.refresh()

    def refresh(self,*args):
        if self.busy:
            return
        self.measured=None
        self.tabs.setCurrentIndex(0)
        self.tabs.setTabEnabled(1,False)
        self.save.setEnabled(False)
        self.send.setEnabled(False)
        for c in self.canvases:
            c.figure.clear()
            c.draw_idle()
        k=self.kind.currentData()
        for key,allowed in dict(gap=['edge'],span=['branch','tee','wilkinson'],delay=['tee','wilkinson'],
                                resistance=['hybrid','wilkinson']).items():
            self.fields[key].setEnabled(k in allowed)
        try:
            d=Circuit(kind=k,**{name:w.value() for name,w in self.fields.items()},**self.materials.values())
            board,cu,pads,load,info=d.layout()
            fig=self.canvases[0].figure
            ax=fig.add_subplot()
            ax.fill(*board.exterior.xy,color="#b2d7c8")
            for p in cu:
                ax.fill(*p.exterior.xy,color="#cb8024")
                for hole in p.interiors:
                    ax.fill(*hole.xy,color="#b2d7c8")
            if load:
                a,b,r=load
                ax.plot([a[0],b[0]],[a[1],b[1]],"o-",color="#932456",label=f"R = {r:g} Ω")
                ax.legend(loc='lower right')
            for i,(x,y) in enumerate(pads,1):
                ax.plot(x,y,"o",color="#163d60")
                ax.annotate(f"P{i}",(x,y),xytext=(0,8),textcoords="offset points",ha='center',weight='bold')
            ax.set_aspect('equal')
            ax.set(title=KINDS[k]+f"   •   {d.f:g} GHz   •   {d.metal}",xlabel="X (mm)",ylabel="Y (mm)")
            self.info.setText(f"{len(pads)} cổng    •   PCB {info['board_X_mm']:.3f} × {info['board_Y_mm']:.3f} mm    •   W cổng {info['W_port_mm']:.3f} mm    •   W nhánh {info['W_arm_mm']:.3f} mm    •   L nhánh {info['L_quarter_mm']:.3f} mm")
            notes={'edge':'Độ ghép cần xác định qua CST. Khe nhập tay. P4 là cổng cách ly danh định.',
                   'ring':'P1 cổng hiệu, P4 cổng tổng. L nhánh là 1/6 chu vi đường tâm.',
                   'hybrid':'Cổng tổng được kết thúc bằng tải xuống đất. L nhánh là 1/6 chu vi đường tâm.',
                   'branch':'Hai nhánh đứng dùng W cổng. P4 là cổng cách ly danh định.',
                   'tee':'P3 thêm trễ nửa bước sóng dẫn. Không có điện trở cách ly.',
                   'wilkinson':'Điện trở nối hai nhánh trước đoạn trễ P3.'}
            self.status.setText(notes[k]+" Kích thước ban đầu, cần kiểm tra bằng solver.")
            self.active=d
            self.save.setEnabled(True)
            self.send.setEnabled(True)
        except Exception as exc:
            self.status.setText(str(exc))
            self.info.setText("Kiểm tra thông số.")

    def compare(self):
        if not self.send.isEnabled():
            raise ValueError("Cần cấu hình hợp lệ.")
        path=QFileDialog.getOpenFileName(self,"Chọn kết quả đã lưu",str(self.root),"RF (*.cst *.CST *.s3p *.s4p *.S3P *.S4P)")[0]
        if path:
            run=self.run.value()
            net=cst(path,self.unit.currentText(),None if run<0 else run,self.active.z) if path.lower().endswith('.cst') else touchstone(path)
            self.inspect_network(net)

    def inspect_network(self,net):
        phase,diff=metrics(net,self.active.kind)
        fig=self.canvases[1].figure
        fig.clear()
        ax,b,c=fig.subplots(3,1,sharex=True)
        for j in range(net.n):
            ax.plot(net.f,db(net.s[:,j,0]),'.-' if len(net.f)<6 else '-',label=f'S{j+1}1')
        ax.legend(ncol=4)
        ax.set_ylabel("dB")
        b.plot(net.f,diff,'.-')
        b.set_ylabel("P2 − P3 (dB)")
        c.plot(net.f,phase,'.-')
        c.set(ylabel="P3 − P2 (°)",xlabel="GHz")
        for item in (ax,b,c):
            item.grid(alpha=.2)
        self.status.setText(f"{net.source} • {net.z:g} Ω • Pha quy về ±180°. Điểm tín hiệu quá nhỏ được bỏ trống.")
        self.measured=net
        self.tabs.setTabEnabled(1,True)
        self.tabs.setCurrentIndex(1)
        self.canvases[1].draw_idle()

    def open_file(self):
        path=QFileDialog.getOpenFileName(self,"Thiết kế CouplerBalun",str(self.root),"JSON (*.json)")[0]
        if path:
            data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
            if data.get('format')!='uad-coupler-186':
                raise ValueError("Chọn circuit.json.")
            self.restore(Circuit(**data['design']))

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Nơi lưu",str(self.root))
        if folder:
            dest=self.active.export(Path(folder)/datetime.now().strftime("CouplerBalun_%Y%m%d_%H%M%S_%f"))
            for canvas,name in zip(self.canvases,['pcb','curves']):
                if name=="curves" and self.measured is None:
                    continue
                canvas.figure.savefig(dest/(name+'.png'),dpi=160,bbox_inches="tight")
            self.status.setText(str(dest))

            if self.measured is not None:
                m=self.measured
                phase,diff=metrics(m,self.active.kind)
                np.savetxt(dest/'results.csv',np.column_stack((m.f,db(m.s[:,:,0]),diff,phase)),delimiter=',',
                    header='GHz,'+','.join(f'S{i+1}1_dB' for i in range(m.n))+',P2_minus_P3_dB,P3_minus_P2_deg',comments='')

    def generate(self):
        path=QFileDialog.getSaveFileName(self,"Dự án mới",str(self.root/'CouplerBalun.cst'),"CST (*.cst)")[0]
        if path:
            self.setEnabled(False)
            try:
                result=submit(self.host.vba_engine,self.active.plan(),new_path(path),self.root/'antenna_designs',self.status.setText,save_record=save)
                self.status.setText(result['warning'] or str(result['project']))
            finally:
                self.setEnabled(True)
                self.host.sync()
