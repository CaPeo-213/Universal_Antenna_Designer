from pathlib import Path
from datetime import datetime
import numpy as np
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,
    QDoubleSpinBox,QSpinBox,QTabWidget,QTableWidget,QTableWidgetItem,QFileDialog,QMessageBox,
    QAbstractItemView,QCheckBox,QHeaderView)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from results.mimo import touchstone,cst,db
from results import multiport as mp


class Analyzer(QDialog):
    def __init__(self,host=None):
        super().__init__(host)
        self.setWindowTitle('UAD 1.9.4   •   Phân tích mạng nhiều cổng')
        self.resize(1210,810)
        self.root=Path(getattr(host,'project_dir','.'))
        layout=QVBoxLayout(self)
        self.title=QLabel()
        self.title.setStyleSheet('background:#144c63;color:white;padding:9px;font-weight:bold')
        self.title.setWordWrap(True)
        layout.addWidget(self.title)
        def bar():
            row=QHBoxLayout()
            layout.addLayout(row)
            return row
        def button(row,text,fn):
            b=QPushButton(text)
            b.setAutoDefault(False)
            b.clicked.connect(lambda _:self.call(fn))
            row.addWidget(b)
        def field(row,label,value,maximum=1e6,integer=False):
            row.addWidget(QLabel(label))
            w=QSpinBox() if integer else QDoubleSpinBox()
            if not integer:
                w.setDecimals(9)
                w.setSingleStep(.01)
            w.setRange(-1 if integer else 0,maximum)
            w.setKeyboardTracking(False)
            w.setValue(value)
            row.addWidget(w)
            return w
        row=bar()
        button(row,'Mở Touchstone…',lambda:self.open_file(False))
        button(row,'Mở CST…',lambda:self.open_file(True))
        self.unit=QComboBox()
        self.unit.addItems(['GHz','MHz','kHz','Hz'])
        row.addWidget(self.unit)
        self.run=field(row,'Run ID',-1,1000000,True)
        self.run.setSpecialValueText('Mặc định')
        self.cst_z=field(row,'Z gốc CST (Ω)',50)
        row.addStretch()
        button(row,'Mẫu 1×8',lambda:self.load(mp.demo()))
        button(row,'Xuất kết quả…',self.save)
        row=bar()
        self.lo=field(row,'Từ GHz',0)
        self.hi=field(row,'Đến GHz',4)
        self.z=field(row,'Z phân tích (Ω)',50)
        button(row,'Áp dụng dải và Z',self.apply)
        button(row,'Khôi phục',lambda:self.load(self.original))
        row.addStretch()
        row=bar()
        self.drive=field(row,'Cổng vào',1,32,True)
        self.out=field(row,'Cổng ra',2,32,True)
        self.marker=field(row,'Mốc GHz',3.8)
        self.custom=QCheckBox('Tải cổng còn lại (Ω)')
        row.addWidget(self.custom)
        self.load_r=field(row,'',50,1e9)
        self.load_r.setEnabled(False)
        self.custom.toggled.connect(self.load_r.setEnabled)
        self.kind=QComboBox()
        self.kind.addItems(['S','Z','Y'])
        row.addWidget(QLabel('Ma trận'))
        row.addWidget(self.kind)
        self.tabs=QTabWidget()
        layout.addWidget(self.tabs,1)
        self.heat=PreviewCanvas(Figure(layout='constrained'))
        self.curve=PreviewCanvas(Figure(layout='constrained'))
        self.table=QTableWidget(0,7)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setHorizontalHeaderLabels(['Vào','GHz tại RL min','RL min (dB)','VSWR max','Ra mạnh nhất','GHz tại max','S ra max (dB)'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().hide()
        self.matrix_table=QTableWidget()
        self.matrix_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        for widget,label in [(self.heat,'Bản đồ S (dB)'),(self.curve,'Biên độ, pha và trễ nhóm'),
                             (self.table,'Tổng hợp theo cổng'),(self.matrix_table,'Ma trận phức tại mốc')]:
            self.tabs.addTab(widget,label)
        self.info=QLabel()
        self.info.setWordWrap(True)
        self.info.setStyleSheet('background:#dfeeee;color:#144c63;padding:7px')
        layout.addWidget(self.info)
        self.health=QLabel()
        self.health.setWordWrap(True)
        layout.addWidget(self.health)
        self.busy=True
        for w in [self.drive,self.out,self.marker,self.load_r]:
            w.valueChanged.connect(self.update_view)
        self.kind.currentIndexChanged.connect(self.update_view)
        self.custom.toggled.connect(self.update_view)
        self.heat.mpl_connect('button_press_event',self.pick)
        self.curve.mpl_connect('button_press_event',self.pick_frequency)
        self.table.cellDoubleClicked.connect(self.strongest)
        self.matrix_table.cellDoubleClicked.connect(lambda i,j:self.select(i,j))
        self.load(mp.demo())

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,'Mạng nhiều cổng',str(exc))

    def open_file(self,is_cst):
        path=QFileDialog.getOpenFileName(self,'Chọn mạng',str(self.root),
            'CST (*.cst *.CST)' if is_cst else 'Touchstone (*.s*p *.S*P *.ts *.TS)')[0]
        if path:
            run=self.run.value()
            net=cst(path,self.unit.currentText(),None if run<0 else run,self.cst_z.value()) if is_cst else touchstone(path)
            self.load(net)

    def load(self,net):
        self.busy=True
        self.original=net
        self.lo.setValue(float(np.floor(net.f[0]*1e9)/1e9))
        self.hi.setValue(float(np.ceil(net.f[-1]*1e9)/1e9))
        self.z.setValue(net.z)
        self.custom.setChecked(False)
        self.load_r.setValue(net.z)
        for w,v in [(self.drive,1),(self.out,2)]:
            w.setRange(1,net.n)
            w.setValue(v)
        self.marker.setValue(net.f[len(net.f)//2])
        self.busy=False
        self.tabs.setCurrentIndex(0)
        self.apply()

    def apply(self):
        lo,hi=self.lo.value(),self.hi.value()
        if lo>hi:
            raise ValueError('Dải tần bị đảo.')
        net=mp.renorm(mp.band(self.original,lo-1e-12,hi+1e-12),self.z.value())
        rows,sigma,err=mp.summary(net)
        self.net,self.rows=net,rows
        self.applied=(lo,hi,self.z.value())
        self.title.setText(f'{net.n} cổng   •   {net.z:g} Ω   •   {net.f[0]:g}–{net.f[-1]:g} GHz   •   {len(net.f)} điểm   |   {net.source}')
        self.table.setRowCount(net.n)
        for i,row in enumerate(rows):
            for j,x in enumerate(row):
                self.table.setItem(i,j,QTableWidgetItem(f'{x:.7g}'))
        self.health.setText(f'σ lớn nhất {sigma.max():.6g}   •   {np.count_nonzero(sigma>1+1e-7)} điểm vượt ngưỡng thụ động   •   max |Sij − Sji| = {err.max():.4g}   •   Nhấp ô bản đồ hoặc nhấp đúp hàng tổng hợp để xem đường truyền.')
        self.update_view()

    def select(self,i,j,f=None):
        self.busy=True
        self.out.setValue(i+1)
        self.drive.setValue(j+1)
        if f is not None:
            self.marker.setValue(f)
        self.busy=False
        self.update_view()
        self.tabs.setCurrentIndex(1)

    def strongest(self,row,col):
        self.select(self.rows[row][4]-1,row,self.rows[row][5])

    def pick(self,event):
        if event.inaxes is self.ax and event.xdata is not None:
            i,j=int(round(event.ydata)),int(round(event.xdata))
            if 0<=i<self.net.n and 0<=j<self.net.n:
                self.select(i,j)

    def pick_frequency(self,event):
        if event.inaxes and event.xdata is not None:
            self.marker.setValue(event.xdata)

    def update_view(self,*args):
        if self.busy:
            return
        self.ready=False
        try:
            self.render()
            self.ready=True
        except Exception as exc:
            self.info.setText(str(exc))

    def render(self):
        net=self.net
        i,j=self.out.value()-1,self.drive.value()-1
        k=int(abs(net.f-self.marker.value()).argmin())
        self.i,self.j,self.k=i,j,k
        load=self.load_r.value() if self.custom.isChecked() and i!=j else None
        self.termination=load
        self.heat.figure.clear()
        ax=self.ax=self.heat.figure.subplots()
        image=ax.imshow(db(net.s[k]),vmin=-65,vmax=0,cmap='viridis',interpolation='nearest')
        self.heat.figure.colorbar(image,ax=ax,label='dB • thang −65 đến 0')
        ax.set(xticks=range(net.n),yticks=range(net.n),xlabel='Cổng vào',ylabel='Cổng ra',
               title=f'Mạng đầy đủ   •   {net.f[k]:.9g} GHz')
        ax.set_xticklabels(range(1,net.n+1),fontsize=8)
        ax.set_yticklabels(range(1,net.n+1),fontsize=8)
        ax.plot(j,i,'s',ms=max(7,min(30,300/net.n)),mfc='none',mec='white',mew=2)
        self.heat.draw_idle()
        self.matrix_table.clear()
        kind=self.kind.currentText()
        try:
            mat=mp.matrix(net,k,kind)
        except ValueError as exc:
            self.matrix_table.setRowCount(1)
            self.matrix_table.setColumnCount(1)
            self.matrix_table.setItem(0,0,QTableWidgetItem(str(exc)))
            self.matrix_table.setEnabled(False)
        else:
            self.matrix_table.setEnabled(True)
            self.matrix_table.setRowCount(net.n)
            self.matrix_table.setColumnCount(net.n)
            for a,b in np.ndindex(net.n,net.n):
                v=mat[a,b]
                self.matrix_table.setItem(a,b,QTableWidgetItem(f'{v.real:.6g} {v.imag:+.6g}j'))
            self.matrix_table.setCurrentCell(i,j)
        self.matrix_table.resizeColumnsToContents()
        self.curve.figure.clear()
        axes=self.curve.figure.subplots(3,1,sharex=True)
        vals=mp.trace(net,i,j)
        style='.-' if len(net.f)<6 else '-'
        for ax,v,label in zip(axes,vals,['dB','Pha (°)','Trễ (ns)']):
            ax.plot(net.f,v,style,color='#0d6877',label=f'S({i+1},{j+1})')
            ax.axvline(net.f[k],color='#647687',ls=':')
            ax.set_ylabel(label)
            ax.grid(alpha=.2)
        note=''
        if load is not None:
            reduced=mp.pair(net,j,i,load)
            loaded=mp.trace(reduced,1,0)
            for ax,v in zip(axes,loaded):
                ax.plot(net.f,v,style,color='#c06118',label=f'S21 • tải {load:g} Ω')
            note=f'   •   Ghép tải {load:g} Ω → S21 {loaded[0][k]:.3f} dB'
        elif i==j:
            note=f'   •   VSWR {mp.vswr(net.s[k,i,j]):.4g}   •   Chọn hai cổng khác nhau để tách .s2p'
        axes[0].legend()
        axes[-1].set_xlabel('GHz')
        self.curve.draw_idle()
        self.info.setText(f'{net.f[k]:.9g} GHz   •   S({i+1},{j+1}) {vals[0][k]:.3f} dB   •   {vals[1][k]:.3f}°   •   {vals[2][k]:.5g} ns'+note)

    def save(self):
        if self.applied!=(self.lo.value(),self.hi.value(),self.z.value()):
            raise ValueError('Nhấn Áp dụng dải và Z trước khi xuất.')
        if not self.ready:
            raise ValueError('Kiểm tra kết quả trước khi xuất.')
        path=QFileDialog.getExistingDirectory(self,'Thư mục kết quả',str(self.root))
        if path:
            root=mp.export(Path(path)/datetime.now().strftime('Network_%Y%m%d_%H%M%S_%f'),
                           self.net,self.k,self.i,self.j,self.termination)
            for canvas,name in [(self.heat,'map'),(self.curve,'trace')]:
                canvas.figure.savefig(root/(name+'.png'),dpi=150,bbox_inches='tight')
            self.info.setText(str(root))
