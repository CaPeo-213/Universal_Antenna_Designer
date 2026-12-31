from pathlib import Path
from dataclasses import asdict
from datetime import datetime
import numpy as np
from matplotlib.figure import Figure
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QWidget,QFormLayout,QLabel,
    QScrollArea,QDoubleSpinBox,QPushButton,QTabWidget,QFileDialog,QMessageBox)
from gui.qt_canvas import PreviewCanvas
from antennas.arrays import feed,model
from antennas.arrays.station import Station,KEY
from cst_engine.pdf_generation import submit,new_path

LABELS=dict(f="f₀ (GHz)",z="Z vào và tải (Ω)",er="εr PCB cấp",loss="tan δ",h="Độ dày đế",t="Độ dày đồng",
    board_x="PCB dài X",board_y="PCB rộng Y",inlet="Đoạn đầu vào",spacing="Khoảng cách tầng",
    end="Đoạn cuối",pin="Cạnh chân xuyên",gap="Khe cách reflector",pad="Cạnh pad",
    width="W đường chính",narrow="W biến áp",transformer="L biến áp")


class Designer(QDialog):
    def __init__(self,host,arr=None,e=None):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4   •   Mạng cấp phân cực kép 1 × 8")
        self.resize(1180,755)
        layout=QVBoxLayout(self)
        head=QLabel("  P45  /  M45     •     Hai mạng chia chữ T đồng pha, đều công suất     •     Không áp dụng pha và taper của bảng AF")
        head.setStyleSheet("background:#144c63;color:white;padding:10px;font-weight:bold")
        layout.addWidget(head)
        body=QHBoxLayout()
        layout.addLayout(body,1)
        scroll=QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(340)
        pane=QWidget()
        form=QFormLayout(pane)
        scroll.setWidget(pane)
        body.addWidget(scroll)
        self.fields={}
        self.busy=True
        from gui.rf_materials import PCB
        for k,label in dict(pitch="Bước phần tử",rx="Reflector X",ry="Reflector Y",**LABELS).items():
            if k in ('pitch','f','inlet','width'):
                h=QLabel(dict(pitch="01   Mảng và reflector • mm",f="02   Vật liệu và PCB • mm",inlet="03   Định tuyến • mm",width="04   Vi dải • mm  (0 = tự tính)")[k])
                h.setStyleSheet("background:#e3f0f1;color:#145363;padding:6px;font-weight:bold")
                form.addRow(h)
            w=QDoubleSpinBox()
            w.setDecimals(5)
            w.setRange(0,2000)
            w.setSingleStep(.01 if k in ['h','t','gap','pin','width','narrow','loss'] else .5)
            w.setKeyboardTracking(False)
            w.valueChanged.connect(self.refresh)
            self.fields[k]=w
            form.addRow(label,w)
            if k=='loss':
                self.materials=PCB(form,self.fields,self.refresh)
        tabs=QTabWidget()
        body.addWidget(tabs,1)
        self.canvases=[]
        for name in ["PCB phía sau • XY","Chân xuyên • mặt cắt","S11 lý tưởng"]:
            canvas=PreviewCanvas(Figure(layout='constrained'))
            tabs.addTab(canvas,name)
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
        button("Mở array.json / feed.json…",self.open_file)
        button("Khôi phục mẫu",self.reset)
        self.save=button("Xuất JSON + VBA + CSV…",self.export)
        self.send=button("Dựng trên CST 2024…",self.generate)
        button("Đóng",self.reject)
        if arr is None:
            self.reset()
        else:
            self.restore(arr,e,feed.Feed(f=arr.settings['frequency'],z=arr.settings['ohms']))

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,"Mạng cấp",str(exc))

    def reset(self):
        self.restore(*feed.default(),feed.Feed())

    def restore(self,a,e,p):
        if e.key!=KEY or a.settings['layout']!='Linear' or len(a.xyz)!=8:
            raise ValueError("Cần mảng trạm gốc tuyến tính 1×8.")
        self.station=Station(**e.snapshot)
        self.base=a
        self.busy=True
        for k,v in dict(pitch=a.xyz[1,0]-a.xyz[0,0],rx=self.station.reflector_x,ry=self.station.reflector_y,**asdict(p)).items():
            if k in self.fields:
                self.fields[k].setValue(v)
        self.materials.restore(p)
        self.busy=False
        self.refresh()

    def refresh(self,*args):
        if self.busy:
            return
        self.save.setEnabled(False)
        self.send.setEnabled(False)
        for canvas in self.canvases:
            canvas.figure.clear()
            canvas.draw_idle()
        try:
            values={k:w.value() for k,w in self.fields.items()}
            d=feed.replace(self.station,reflector_x=values.pop("rx"),reflector_y=values.pop("ry"))
            dx=values.pop("pitch")
            p=feed.Feed(**values,**self.materials.values())
            a=model.build(dict(self.base.settings,dx=dx,unit="mm",frequency=p.f,ohms=p.z,
                theta=0,phi=0,taper="Uniform"),2)
            e=d.element()
            board,nets,holes=feed.make(a,e,p)
            w,q,l,z,zq,*_=p.dimensions()
            fig=self.canvases[0].figure
            for ax,zoom in zip(fig.subplots(2,1),[False,True]):
                ax.fill(*board.exterior.xy,color="#e5f1ec")
                for net,color in zip(nets,["#087978","#d17523"]):
                    ax.fill(*net["trace"].exterior.xy,color=color,label=net["name"])
                    ax.scatter(*net["xy"].T,s=10,color="#223750")
                    ax.scatter(*net["top"],marker="s",s=28,color=color)
                for hole in holes:
                    ax.plot(*hole.exterior.xy,color="#4c5564",lw=.7)
                ax.set_aspect('equal')
                ax.set(xlabel="X (mm)",ylabel="Y (mm)")
                if zoom:
                    ax.set_xlim(-dx*1.35,dx*1.35)
                    ax.set_ylim(-p.board_y*.55,p.board_y*.55)
                    ax.set_title("Hai phần tử giữa • Viền xám là lỗ trên reflector")
                else:
                    ax.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,1.38))
                    for i,(x,y) in enumerate(nets[0]["xy"]):
                        ax.text(x-7,y+3,str(i+1),ha="center",fontsize=8)
            ax=self.canvases[1].figure.add_subplot()
            g=-d.thickness
            bottom=g-p.h
            def rect(a,b,y,v,c,title):
                ax.fill_between([a,b],y,v,color=c,label=title)
            r=p.pin/2
            for sign in (1,-1):
                rect(sign*(r+p.gap),sign*(r+p.gap+2),g,0,"#8599ae","Reflector" if sign==1 else None)
                rect(sign*r,sign*(r+p.gap+2),bottom,g,"#91cbb6","PCB cấp" if sign==1 else None)
            rect(-r,r,bottom,d.port_gap,"#b76520","Chân xuyên")
            rect(-p.pad/2,p.pad/2,bottom-p.t,bottom,"#d99831","Pad")
            rect(-r-d.pcb,-r,0,d.port_gap+1,"#58897e","PCB balun")
            rect(-r,-r+d.foil,d.port_gap,d.port_gap+1,"#de7426","Đường cấp balun")
            ax.set(xlabel="Khoảng cách ngang cục bộ (mm)",ylabel="Z (mm)",title="Mặt cắt tại chân balun • Phía dưới reflector là mạng cấp")
            ax.set_aspect("equal",adjustable="datalim")
            ax.legend(loc="upper left",fontsize=8)
            ax.margins(y=.13)
            ax=self.canvases[2].figure.add_subplot()
            x,y=feed.response(a,p)
            ax.plot(x,np.maximum(y,-60),color="#087978")
            ax.axvline(p.f,ls=":",color="#d17523")
            ax.set(xlabel="GHz",ylabel="S11 (dB) • sàn −60 dB",title="Mô hình đường truyền không tổn hao • 8 tải thuần trở mỗi mạng")
            ax.grid(alpha=.25)
            for canvas in self.canvases:
                canvas.draw_idle()
            self.active=(a,e,p)
            self.info.setText(f"{d.shape}   •   W = {w:.3f} mm ({z:.2f} Ω)   •   W biến áp = {q:.3f} mm ({zq:.2f} Ω)   •   L biến áp = {l:.3f} mm   •   Mỗi nhánh {nets[0]['paths'][0]:.2f} mm")
            self.status.setText("Hai đầu vào độc lập. Đồ thị lý tưởng bỏ qua ký sinh, tổn hao và ghép anten. Cần đối chiếu bằng CST.")
            self.save.setEnabled(True)
            self.send.setEnabled(True)
        except Exception as exc:
            self.info.setText("Kiểm tra kích thước")
            self.status.setText(str(exc))

    def open_file(self):
        path=QFileDialog.getOpenFileName(self,"Chọn thiết kế",str(self.root),"JSON (*.json)")[0]
        if path:
            self.restore(*feed.load(path))

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Nơi lưu",str(self.root))
        if folder:
            dest=feed.export(Path(folder)/datetime.now().strftime("Feed_%Y%m%d_%H%M%S_%f"),*self.active)
            for canvas,name in zip(self.canvases,['pcb','pin','ideal']):
                canvas.figure.savefig(dest/(name+'.png'),dpi=160,bbox_inches="tight")
            self.status.setText(str(dest))

    def generate(self):
        path=QFileDialog.getSaveFileName(self,"Dự án mới",str(self.root/'Feed_1x8.cst'),"CST (*.cst)")[0]
        if not path:
            return
        target=new_path(path)
        job=feed.plan(*self.active)
        if QMessageBox.question(self,"CST",f"Tạo {target} với hai cổng P45 và M45? Solver chưa chạy.",QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:
            return
        self.setEnabled(False)
        try:
            result=submit(self.host.vba_engine,job,target,self.root/'antenna_designs',self.status.setText,save_record=feed.save)
            self.status.setText(result['warning'] or str(result['project']))
        finally:
            self.setEnabled(True)
            self.host.sync()
