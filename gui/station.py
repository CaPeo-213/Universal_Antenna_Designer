from PySide6.QtWidgets import (QDialog,QCheckBox,QFormLayout,QWidget,QTabWidget,QDoubleSpinBox,
    QVBoxLayout,QHBoxLayout,QComboBox,QLabel,QPushButton,QScrollArea)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from antennas.arrays.station import Station,SHAPES

GROUPS=[
 ("Radiator",dict(width="Rộng X",depth="Dài Y",gap="Khe giữa",corner="Bán kính góc",slot_w="Rộng khe E",slot_h="Cao khe E",kerf="Bề rộng nét E",stem="Vị trí khe E",rim="Bề rộng vòng")),
 ("Balun",dict(tongue="Rộng tai PCB",clearance="Hở mỗi bên",protrude="Nhô khỏi mặt trên",board="Rộng PCB",height="Cao PCB",pcb="Dày đế chung",foil="Dày kim loại",er="εr",loss="tan δ",wing="Rộng cánh",tab="Rộng tai",slot="Khe đặt tay (0 tự tính)",fit="Hở mỗi bên rãnh",joint="Độ sâu ghép từ đỉnh",span1="Nhịp U P45",span2="Nhịp U M45",trace1="Nét U P45",trace2="Nét U M45",line="Đường vào",port_gap="Khe cổng")),
 ("Reflector",dict(reflector_x="Chiều dài X",reflector_y="Chiều rộng Y",thickness="Dày tấm",wall="Cao vách ±Y (0 tắt)"))]


class Editor(QDialog):
    def __init__(self,parent):
        super().__init__(parent)
        self.setWindowTitle("Anten trạm gốc   /   Kích thước mm")
        self.resize(950,640)
        layout=QVBoxLayout(self)
        layout.addWidget(QLabel("Mô hình tham khảo • Hai mặt balun vẽ chồng để đối chiếu • Kích thước tính bằng mm"))
        row=QHBoxLayout()
        layout.addLayout(row,1)
        tabs=QTabWidget()
        tabs.setMinimumWidth(335)
        row.addWidget(tabs)
        self.fields={}
        self.shape=QComboBox()
        self.shape.addItems(SHAPES)
        self.shape.setCurrentText(parent.e.snapshot['shape'])
        for title,params in GROUPS:
            page=QWidget()
            scroll=QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setWidget(page)
            tabs.addTab(scroll,title)
            form=QFormLayout(page)
            if title=='Radiator':
                form.addRow("Dạng",self.shape)
            if title=='Balun':
                self.cut=QCheckBox("Auto Cut • Tai xuyên radiator")
                self.cut.setChecked(parent.e.snapshot['auto_cut'])
                self.cut.toggled.connect(self.update_plot)
                form.addRow(self.cut)
                self.straight=QCheckBox("Rãnh thẳng để lắp trượt")
                self.straight.setChecked(parent.e.snapshot.get("straight",False))
                self.straight.toggled.connect(self.update_plot)
                form.addRow(self.straight)
            for key,text in params.items():
                w=QDoubleSpinBox()
                w.setDecimals(4)
                w.setRange(0,2000)
                w.setSingleStep(.01 if parent.e.snapshot[key]<1 else .1)
                w.setValue(parent.e.snapshot[key])
                w.setKeyboardTracking(False)
                self.fields[key]=w
                form.addRow(text,w)
                w.valueChanged.connect(self.update_plot)
        from gui.rf_materials import PCB,select
        page=QWidget()
        tabs.addTab(page,"Vật liệu")
        form=QFormLayout(page)
        snap=Station(**parent.e.snapshot)
        self.materials=PCB(form,self.fields,self.update_plot,snap.metal,
            dict(balun_metal=("Kim loại balun",snap.balun_metal),reflector_metal=("Reflector",snap.reflector_metal)))
        form.labelForField(self.materials.sub).setText("Đế radiator")
        form.labelForField(self.materials.metal).setText("Kim loại radiator")
        self.bsub=select(form,"Đế balun",False,snap.balun_substrate,"Theo radiator")
        self.bsub.currentIndexChanged.connect(self.update_plot)
        self.canvas=PreviewCanvas(Figure(layout='constrained'))
        right=QTabWidget()
        right.addTab(self.canvas,"Các mặt PCB")
        self.detail=PreviewCanvas(Figure(layout="constrained"))
        right.addTab(self.detail,"Phóng to khớp balun")
        self.tabs_view=PreviewCanvas(Figure(layout="constrained"))
        right.addTab(self.tabs_view,"4 tai và lỗ radiator")
        row.addWidget(right,1)
        self.note=QLabel()
        self.note.setWordWrap(True)
        layout.addWidget(self.note)
        self.ok=QPushButton("Áp dụng kích thước")
        self.ok.clicked.connect(self.accept)
        self.ok.setAutoDefault(False)
        layout.addWidget(self.ok)
        self.shape.currentTextChanged.connect(self.update_plot)
        self.update_plot()

    def update_plot(self,*args):
        fig=self.canvas.figure
        fig.clear()
        self.detail.figure.clear()
        self.tabs_view.figure.clear()
        self.ok.setEnabled(False)
        for k in ('slot_w','slot_h','kerf','stem','rim'):
            self.fields[k].setEnabled(self.shape.currentIndex()==(2 if k=='rim' else 0))
        for k in ('tongue','clearance','protrude'):
            self.fields[k].setEnabled(self.cut.isChecked())
        self.straight.setEnabled(self.fields['slot'].value()==0)
        self.fields['fit'].setEnabled(self.fields['slot'].value()==0)
        try:
            self.design=Station(self.shape.currentText(),auto_cut=self.cut.isChecked(),straight=self.straight.isChecked(),**self.materials.values(),balun_substrate=self.bsub.currentData(),**{k:w.value() for k,w in self.fields.items()})
            e=self.design.element()
            axes=fig.subplot_mosaic('AA;BC')
            for key,title,parts in zip('ABC',['Radiator','Balun P45','Balun M45'],[e.parts[:5],e.parts[5:9],e.parts[9:13]]):
                ax=axes[key]
                for i,p in enumerate(parts):
                    color='#b6dbcd' if p.dielectric else '#135683' if i==3 and key!='A' else '#d88a34'
                    ax.fill(*p.profile.exterior.xy,color=color)
                    for hole in p.profile.interiors:
                        ax.fill(*hole.xy,color="white" if p.dielectric else "#b6dbcd")
                if key=="A":
                    for ring in e.parts[0].profile.interiors:
                        ax.plot(*ring.xy,color="#9c2424",lw=1)
                ax.set_title(title)
                ax.set_aspect('equal')
            self.design.ground(self.parent().arr,e)
            d=self.design
            from shapely import box
            from antennas.arrays.balun_xy import validate
            stacks=validate(e)
            if d.auto_cut:
                from shapely import Polygon
                holes=[Polygon(r) for r in e.parts[0].profile.interiors]
                for i,(ax,tab) in enumerate(zip(self.tabs_view.figure.subplots(2,2).flat,e.parts[13:]),13):
                    poly=tab.profile
                    slot=min(holes,key=lambda r:r.centroid.distance(poly.centroid))
                    delta=slot.centroid.distance(poly.centroid)
                    parent=5 if i<15 else 9
                    x,y=poly.centroid.coords[0]
                    size=max(d.tongue,d.pcb)/1.35+d.clearance
                    for piece in stacks[parent]:
                        if piece.high==d.height:
                            ax.fill(*piece.xy.exterior.xy,color='#b9d6ed')
                    ax.set(xlim=(x-size,x+size),ylim=(y-size,y+size))
                    ax.fill(*slot.exterior.xy,color="#f7dcaa",ec="#aa6200")
                    ax.fill(*poly.exterior.xy,color="#248879")
                    ax.plot(*poly.centroid.xy,"+k")
                    ax.set_aspect("equal")
                    ax.set_title(f"B{parent} + B{i} • Δ tâm {delta:.5f} mm")
                self.tabs_view.figure.suptitle(f"Thân lam • Tai lục • Lỗ cam • Hở mỗi bên {d.clearance:g} mm")
            else:
                self.tabs_view.figure.text(.5,.5,"Bật Auto Cut trong thẻ Balun để xem tai xuyên.",ha="center")
            stop=d.height-d.joint
            axes=self.detail.figure.subplots(2,1)
            for ax,j,sign,label in zip(axes,[5,9],[-1,1],["P45","M45"]):
                a=d.pcb/2
                zcross=d.height-(5.5 if j==5 else 2)
                dz=(d.trace2 if j==5 else d.trace1)/2
                lo,hi=sorted([stop,zcross+sign*(dz+.25)])
                xy=box(-1.6*d.slit,lo-.4,1.6*d.slit,hi+.4)
                for poly,color,name in [(e.parts[j].profile.intersection(xy),'#298777','PCB nhận'),
                        (box(-a,lo,a,hi),'#90b6d6','PCB cài'),
                        (box(sign*a,zcross-dz,sign*(a+d.foil),zcross+dz),'#d88428','Đường đồng')]:
                    ax.fill(*poly.exterior.xy,color=color,label=name)
                ax.axhline(stop,color='#464646',ls=':',lw=.8)
                ax.set(title=label+" • Bao lắp nhìn theo phương vuông góc PCB",xlabel="U (mm)",ylabel="Z (mm)")
                ax.legend(fontsize=7,loc="upper right")
            self.note.setText(f"Thân {(d.slit if d.straight or d.slot else d.pcb+2*d.fit):.4f} mm • Tại đồng {d.slit:.4f} mm • Hở mỗi bên {(d.slit-d.pcb-d.foil)/2:.4f} mm • Hai mép ghép cùng Z = {stop:.4f} mm. Kiểm tra dung sai trước khi gia công.")
            self.ok.setEnabled(True)
        except Exception as exc:
            self.note.setText(str(exc))
        self.canvas.draw_idle()
        self.detail.draw_idle()
        self.tabs_view.draw_idle()
