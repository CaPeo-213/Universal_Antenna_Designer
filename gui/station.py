from PySide6.QtWidgets import (QDialog,QCheckBox,QFormLayout,QWidget,QTabWidget,QDoubleSpinBox,
    QVBoxLayout,QHBoxLayout,QComboBox,QLabel,QPushButton,QScrollArea)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from antennas.arrays.station import Station,SHAPES

GROUPS=[
 ("Radiator",dict(width="Rộng X",depth="Dài Y",gap="Khe giữa",corner="Bán kính góc",slot_w="Rộng khe E",slot_h="Cao khe E",kerf="Bề rộng nét E",stem="Vị trí khe E",rim="Bề rộng vòng")),
 ("Balun",dict(tongue="Rộng tai PCB",clearance="Hở mỗi bên",protrude="Nhô khỏi mặt trên",board="Rộng PCB",height="Cao PCB",pcb="Dày đế chung",foil="Dày kim loại",er="εr",loss="tan δ",wing="Rộng cánh",tab="Rộng tai",slot="Khe lắp PCB",span1="Nhịp U P45",span2="Nhịp U M45",trace1="Nét U P45",trace2="Nét U M45",line="Đường vào",port_gap="Khe cổng")),
 ("Reflector",dict(reflector_x="Chiều dài X",reflector_y="Chiều rộng Y",thickness="Dày tấm",wall="Cao vách ±Y (0 tắt)"))]


class Editor(QDialog):
    def __init__(self,parent):
        super().__init__(parent)
        self.setWindowTitle("Anten trạm gốc   /   Kích thước mm")
        self.resize(950,640)
        layout=QVBoxLayout(self)
        layout.addWidget(QLabel("Mô hình tham khảo • PEC • Hai mặt balun vẽ chồng để đối chiếu • Kích thước tính bằng mm"))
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
        self.canvas=PreviewCanvas(Figure(layout='constrained'))
        row.addWidget(self.canvas,1)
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
        self.ok.setEnabled(False)
        for k in ('slot_w','slot_h','kerf','stem','rim'):
            self.fields[k].setEnabled(self.shape.currentIndex()==(2 if k=='rim' else 0))
        for k in ('tongue','clearance','protrude'):
            self.fields[k].setEnabled(self.cut.isChecked())
        try:
            self.design=Station(self.shape.currentText(),auto_cut=self.cut.isChecked(),**{k:w.value() for k,w in self.fields.items()})
            e=self.design.element()
            axes=fig.subplot_mosaic('AA;BC')
            for key,title,parts in zip('ABC',['Radiator','Balun P45','Balun M45'],[e.parts[:5],e.parts[5:9],e.parts[9:]]):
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
            self.note.setText("Kích thước hợp lệ. Kiểm tra độ ghép và phối hợp bằng mô phỏng CST.")
            self.ok.setEnabled(True)
        except Exception as exc:
            self.note.setText(str(exc))
        self.canvas.draw_idle()
