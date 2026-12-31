"""Two-port circuit editor and frequency sweep."""
import json
from datetime import datetime
from pathlib import Path
import numpy as np
from PySide6.QtWidgets import (QDialog,QComboBox,QSpinBox,QVBoxLayout,QHBoxLayout,QWidget,
    QFormLayout,QLabel,QScrollArea,QDoubleSpinBox,QPushButton,QTabWidget,QFileDialog,
    QMessageBox,QCheckBox,QTableWidget,QHeaderView,QAbstractItemView)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from gui.rf_materials import PCB
from simulation.rf_circuit import Ladder,LABELS,PRESETS
from simulation.coupler import save
from results.mimo import db,cst,touchstone
from cst_engine.pdf_generation import submit,new_path

FIELDS={'low':'Từ GHz','high':'Đến GHz','points':'Số điểm','z':'Z cổng (Ω)',
        'er':'εr','loss':'tan δ','h':'Dày đế','t':'Dày kim loại','width':'W chính (0 tự tính)',
        'lead':'Dài mỗi đầu vào/ra','pad':'Dài mỗi pad','gap':'Khe nối tiếp','margin':'Lề PCB'}


def number(integer=False):
    widget=QSpinBox() if integer else QDoubleSpinBox()
    if not integer:
        widget.setDecimals(7)
        widget.setSingleStep(.1)
    widget.setRange(0,1000000)
    widget.setKeyboardTracking(False)
    return widget


class Designer(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4  •  RF Circuit Simulator")
        self.resize(1230,785)
        self.busy=True
        layout=QVBoxLayout(self)
        head=QLabel("RF   /   MẠCH HAI CỔNG      •      Thứ tự từ P1 đến P2      •      Kích thước mm")
        head.setStyleSheet("background:#144c63;color:white;padding:10px;font-weight:bold")
        layout.addWidget(head)
        row=QHBoxLayout()
        layout.addLayout(row,1)
        left=QTabWidget()
        left.setMinimumWidth(425)
        row.addWidget(left,2)
        edit=QWidget()
        left.addTab(edit,'Mạch')
        stack=QVBoxLayout(edit)
        bar=QHBoxLayout()
        stack.addLayout(bar)
        self.preset=QComboBox()
        self.preset.addItems(list(PRESETS))
        bar.addWidget(self.preset,1)
        def button(bar,title,fn):
            b=QPushButton(title)
            b.setAutoDefault(False)
            b.clicked.connect(lambda checked=False:self.call(fn))
            bar.addWidget(b)
            return b
        button(bar,'Nạp mẫu',lambda:self.restore(Ladder(PRESETS[self.preset.currentText()])))
        self.table=QTableWidget(0,3)
        self.table.setHorizontalHeaderLabels(['Phần tử','Giá trị','W vi dải'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(0,QHeaderView.ResizeToContents)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        stack.addWidget(self.table,1)
        bar=QHBoxLayout()
        stack.addLayout(bar)
        button(bar,'+ Thêm',lambda:self.add(('SR',50,0)))
        button(bar,'↑',lambda:self.move(-1))
        button(bar,'↓',lambda:self.move(1))
        button(bar,'Xóa',lambda:self.move(0))
        self.pads=QCheckBox('Tính cả đường vào/ra và pad khi quét')
        self.pads.toggled.connect(self.refresh)
        stack.addWidget(self.pads)
        info=QLabel("W = 0 dùng bề rộng chính. Chọn hàng để di chuyển. Nạp mẫu thay toàn bộ thiết kế. CST luôn dựng đầy đủ pad.")
        info.setWordWrap(True)
        stack.addWidget(info)
        scroll=QScrollArea()
        scroll.setWidgetResizable(True)
        pane=QWidget()
        scroll.setWidget(pane)
        left.addTab(scroll,"Quét và vật liệu")
        form=QFormLayout(pane)
        self.fields={}
        for key,title in FIELDS.items():
            w=number(key=='points')
            w.valueChanged.connect(self.refresh)
            self.fields[key]=w
            form.addRow(title,w)
            if key=='loss':
                self.materials=PCB(form,self.fields,self.refresh)
        self.unit=QComboBox()
        self.unit.addItems(['GHz','MHz','kHz','Hz'])
        form.addRow('Trục kết quả CST',self.unit)
        self.run=QSpinBox()
        self.run.setRange(-1,1000000)
        self.run.setValue(-1)
        self.run.setSpecialValueText('Mặc định')
        form.addRow('Run ID',self.run)
        self.tabs=QTabWidget()
        row.addWidget(self.tabs,3)
        self.graph=PreviewCanvas(Figure(layout='constrained'))
        self.board=PreviewCanvas(Figure(layout='constrained'))
        self.tabs.addTab(self.graph,'S-parameters và pha')
        self.schema=PreviewCanvas(Figure(layout='constrained'))
        view=QScrollArea()
        view.setWidgetResizable(True)
        view.setWidget(self.schema)
        self.tabs.addTab(view,'Sơ đồ nguyên lý')
        self.tabs.addTab(self.board,'PCB và linh kiện')
        self.status=QLabel()
        self.status.setWordWrap(True)
        self.status.setStyleSheet("background:#def0ef;color:#154965;padding:8px")
        layout.addWidget(self.status)
        bar=QHBoxLayout()
        layout.addLayout(bar)
        button(bar,"Mở rf.json…",self.open_file)
        button(bar,"Quét lại",self.refresh)
        self.actions=[button(bar,"So sánh .s2p / .cst…",self.compare),
                      button(bar,"Xuất mẫu…",self.export),
                      button(bar,"Dựng trên CST 2024…",self.generate)]
        button(bar,"Đóng",self.reject)
        self.restore(Ladder(next(iter(PRESETS.values()))))

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,"RF Circuit",str(exc))

    def add(self,item):
        i=self.table.rowCount()
        if i>=64:
            raise ValueError("Tối đa 64 phần tử.")
        k,v,w=item
        self.table.insertRow(i)
        combo=QComboBox()
        for key,label in LABELS.items():
            combo.addItem(label,key)
        combo.setCurrentIndex(combo.findData(k))
        value,width=number(),number()
        value.setValue(v)
        width.setValue(w)
        for j,widget in enumerate((combo,value,width)):
            self.table.setCellWidget(i,j,widget)
        combo.currentIndexChanged.connect(self.refresh)
        value.valueChanged.connect(self.refresh)
        width.valueChanged.connect(self.refresh)
        self.table.selectRow(i)
        self.refresh()

    def rows(self):
        cell=self.table.cellWidget
        return [(cell(i,0).currentData(),cell(i,1).value(),cell(i,2).value())
                for i in range(self.table.rowCount())]

    def move(self,direction):
        i=self.table.currentRow()
        rows=self.rows()
        j=i+direction
        if i<0 or not 0<=j<len(rows):
            return
        if direction:
            rows[i],rows[j]=rows[j],rows[i]
        else:
            rows.pop(i)
        self.busy=True
        self.table.setRowCount(0)
        for item in rows:
            self.add(item)
        self.busy=False
        if rows:
            self.table.selectRow(min(j,len(rows)-1))
        self.refresh()

    def restore(self,d):
        d.route()
        self.busy=True
        try:
            self.table.setRowCount(0)
            for item in d.rows:
                self.add(item)
            for k,w in self.fields.items():
                w.setValue(getattr(d,k))
            self.materials.restore(d)
            self.pads.setChecked(d.include_pads)
        finally:
            self.busy=False
        self.refresh()

    def refresh(self,*_):
        if self.busy:
            return
        for b in self.actions:
            b.setEnabled(False)
        self.schema.figure.clear()
        self.schema.draw_idle()
        self.board.figure.clear()
        self.graph.figure.clear()
        try:
            rows=self.rows()
            for i,(k,_,_) in enumerate(rows):
                self.table.cellWidget(i,2).setEnabled(k=='TL')
            d=Ladder(rows,include_pads=self.pads.isChecked(),**self.materials.values(),
                     **{k:w.value() for k,w in self.fields.items()})
            net=d.simulate()
            board,polys,seq=d.layout()
            ax=self.board.figure.subplots()
            ax.fill(*board.exterior.xy,color='#b2d7c8')
            for p in polys:
                ax.fill(*p.exterior.xy,color='#d88a34')
            count=0
            for k,v,x,y,w in seq:
                if k=='pad':
                    continue
                count+=1
                if k!='TL':
                    ax.plot([x,y],[0,0],'o-',color='#812152')
                ax.annotate(f'{count} {k} {v:g}',((x+y)/2,0),xytext=(0,35 if count%2 else -45),
                    textcoords='offset points',rotation=45,ha='center',fontsize=8,
                    arrowprops=dict(arrowstyle='-',color='#344d64'))
            for x,name in [(0,'P1'),(seq[-1][3],'P2')]:
                ax.plot(x,0,'o',color='#144c63')
                ax.text(x,0,name,va='bottom')
            ax.set_aspect('equal')
            ax.set(xlabel='X (mm)',ylabel='Y (mm)',title=f'{d.metal}  •  W = {seq[0][-1]:.4f} mm')
            self.schema.setMinimumWidth(max(300,len(rows)*115))
            schematic(self.schema.figure,rows)
            self.schema.draw_idle()
            self.active,self.net=d,net
            self.plot()
            self.status.setText(f'{d.points} điểm • {d.low:g}–{d.high:g} GHz • {d.z:g} Ω • {d.metal} • Mô hình tuyến tính, tổn hao vi dải gần đúng.')
            for b in self.actions:
                b.setEnabled(True)
        except Exception as exc:
            self.status.setText(str(exc))
        self.board.draw_idle()
        self.graph.draw_idle()

    def plot(self,other=None):
        self.graph.figure.clear()
        ax,b=self.graph.figure.subplots(2,1,sharex=True,height_ratios=[2,1])
        for net,style in [(self.net,'-'),(other,'--')]:
            if net is None:
                continue
            for i,j,color in [(0,0,'#14667c'),(1,0,'#d87522'),(1,1,'#75528e')]:
                ax.plot(net.f,db(net.s[:,i,j]),style,color=color,
                        label=f'S{i+1}{j+1} '+('UAD' if net is self.net else 'file'))
            b.plot(net.f,np.angle(net.s[:,1,0],deg=True),style,color='#14667c')
        ax.set_ylabel('dB')
        ax.legend(ncol=3)
        b.set(xlabel='GHz',ylabel='Pha S21 (°)')
        for a in (ax,b):
            a.grid(alpha=.25)
        self.graph.draw_idle()

    def compare(self):
        path=QFileDialog.getOpenFileName(self,'Kết quả',str(self.root),'RF (*.s2p *.S2P *.cst *.CST)')[0]
        if path:
            run=self.run.value()
            n=cst(path,self.unit.currentText(),None if run<0 else run,self.active.z) if path.lower().endswith('.cst') else touchstone(path)
            if n.n!=2 or not np.isclose(n.z,self.active.z):
                raise ValueError("Cần mạng hai cổng cùng Z tham chiếu.")
            self.plot(n)
            self.tabs.setCurrentIndex(0)
            self.status.setText('Nét đứt • '+path)

    def open_file(self):
        path=QFileDialog.getOpenFileName(self,"Thiết kế RF",str(self.root),"JSON (*.json)")[0]
        if path:
            data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
            if data.get('format')!='uad-rf-187':
                raise ValueError('Chọn rf.json.')
            self.restore(Ladder(**data['design']))

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Nơi lưu",str(self.root))
        if folder:
            dest=self.active.export(Path(folder)/datetime.now().strftime("RF_%Y%m%d_%H%M%S_%f"))
            for canvas,name in [(self.graph,'curves'),(self.board,'pcb'),(self.schema,'schematic')]:
                canvas.figure.savefig(dest/(name+'.png'),dpi=150,bbox_inches='tight')
            self.status.setText(str(dest))

    def generate(self):
        path=QFileDialog.getSaveFileName(self,"Dự án mới",str(self.root/'RF_Circuit.cst'),"CST (*.cst)")[0]
        if path:
            self.setEnabled(False)
            try:
                result=submit(self.host.vba_engine,self.active.plan(),new_path(path),self.root/'antenna_designs',self.status.setText,save_record=save)
                self.status.setText(result['warning'] or str(result['project']))
            finally:
                self.setEnabled(True)
                self.host.sync()


def schematic(fig,rows):
    """Use fixed-width cells so component values never change the circuit topology."""
    from matplotlib.patches import Rectangle
    ax=fig.subplots()
    color='#174965'
    def wire(x,y,u,v):
        ax.plot([x,u],[y,v],color=color,lw=1.6)
    def symbol(k,xc):
        def path(x,y):
            x,y=np.asarray(x),np.asarray(y)
            if k.startswith('P'):
                x,y=y,-x-1.2
            ax.plot(xc+x,y,lw=1.6,color=color)
        if k[1]=='R':
            path(np.linspace(-.6,.6,9),[0,.18,-.18,.18,-.18,.18,-.18,.18,0])
        elif k[1]=='C':
            for sign in (-1,1):
                path([sign*.6,sign*.09],[0,0])
                path([sign*.09]*2,[-.32,.32])
        else:
            phase=np.linspace(0,4*np.pi,100)
            path(np.linspace(-.6,.6,100),.28*abs(np.sin(phase)))
    width=len(rows)*3
    for i,(k,value,w) in enumerate(rows):
        x=3*i+1.5
        if k.startswith('P'):
            wire(x-1.5,0,x+1.5,0)
            ax.plot(x,0,'o',color=color,ms=5)
            wire(x,0,x,-.6)
            symbol(k,x)
            wire(x,-1.8,x,-2.25)
            for level in range(3):
                a=.38-.12*level
                wire(x-a,-2.25-level*.12,x+a,-2.25-level*.12)
        else:
            wire(x-1.5,0,x-.6,0)
            wire(x+.6,0,x+1.5,0)
            if k=='TL':
                ax.add_patch(Rectangle((x-.6,-.22),1.2,.44,fc='#dfa456',ec=color))
                ax.text(x,-.8,f'W {w:g}' if w else 'W chính',ha='center',fontsize=8)
            else:
                symbol(k,x)
        unit={'R':'Ω','L':'nH','C':'pF'}[k[1]] if k!='TL' else 'mm'
        ax.text(x,.58,f'{k}{i+1}\n{value:g} {unit}',ha='center',color=color,fontsize=9)
    for x,name in [(0,'P1'),(width,'P2')]:
        ax.plot(x,0,'o',color='#d87522')
        ax.text(x,-.65,name,ha='center',weight='bold')
    ax.set(xlim=(-.65,width+.65),ylim=(-3,2))
    ax.set_aspect('equal')
    ax.axis('off')
