"""Offline CST export viewer and panel acceptance dashboard."""
from pathlib import Path
import numpy as np
from PySide6.QtCore import Qt,QTimer
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,
    QDoubleSpinBox,QTabWidget,QWidget,QFileDialog,QMessageBox,QCheckBox,QTableWidget,
    QTableWidgetItem,QHeaderView,QProgressDialog,QApplication)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg,NavigationToolbar2QT
from matplotlib import animation,cm,colors
from radiation import analysis as ra
from results.mimo import touchstone,cst

DEMO=Path(__file__).resolve().parents[1]/'docs/field193'
EXAMPLES=dict(zip(ra.FIELDS,['E','H','Js','J','Flow','Loss']))
LABELS=['GHz','Pol °','G dBi','Gr dBi','D dBi','η rad %','η tot %','θ °','φ °','AZ °','EL °',
        'FNBW AZ','FNBW EL','FBR','SLL','XPD 0°','XPD −60°','XPD +60°','Squint °','Tilt °','Null L','Null R','AR dB','S11','S22','S21']


def bar(parent):
    h=QHBoxLayout()
    parent.addLayout(h)
    return h


def choice(h,values):
    w=QComboBox()
    w.addItems(list(values))
    h.addWidget(w)
    return w


def num(h,label,value,lo=-999,hi=999,places=2):
    h.addWidget(QLabel(label))
    w=QDoubleSpinBox()
    w.setDecimals(places)
    w.setRange(lo,hi)
    w.setValue(value)
    h.addWidget(w)
    return w


def check(h,label,on=False):
    w=QCheckBox(label)
    w.setChecked(on)
    h.addWidget(w)
    return w


def fmt(x):
    if x is None or isinstance(x,float) and not np.isfinite(x): return '—'
    return f'{x:.3f}' if isinstance(x,float) else str(x)


def writer(path,fps):
    ext=Path(path).suffix.lower()
    if ext=='.gif': return animation.PillowWriter(fps=fps)
    if ext!='.mp4': raise ValueError('Chọn đuôi .gif hoặc .mp4.')
    if not animation.FFMpegWriter.isAvailable():
        import matplotlib
        try:
            import imageio_ffmpeg
            matplotlib.rcParams['animation.ffmpeg_path']=imageio_ffmpeg.get_ffmpeg_exe()
        except ImportError:
            raise RuntimeError('Cần FFmpeg trong PATH hoặc cài imageio-ffmpeg.')
    return animation.FFMpegWriter(fps=fps,codec='libx264',extra_args=['-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-pix_fmt','yuv420p','-threads','2'])


class Analyzer(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle('UAD 1.9.4   •   Field & Radiation Analyzer')
        self.setWindowFlag(Qt.WindowMaximizeButtonHint)
        self.resize(1260,815)
        self.field=None
        self.demo_active=False
        self.bank={}
        self.net=None
        self.paths={}
        self.phase=0.
        self.rows=[]
        self.busy=False
        self.timer=QTimer(self)
        self.timer.timeout.connect(lambda:self.call(self.advance))
        layout=QVBoxLayout(self)
        top=bar(layout)
        title=QLabel('FIELD & RADIATION ANALYZER')
        title.setStyleSheet('font-size:18px;color:#125a72;font-weight:bold')
        top.addWidget(title)
        top.addStretch()
        self.btn(top,'Mẫu ±45°',self.demo)
        self.btn(top,'Xóa dữ liệu',self.clear)
        self.tabs=QTabWidget()
        layout.addWidget(self.tabs,1)
        def tab(label):
            w=QWidget()
            self.tabs.addTab(w,label)
            return QVBoxLayout(w)
        near=tab('01   Trường điện từ')
        far=tab('02   Bức xạ')
        base=tab('03   Trạm gốc ±45°')
        h=bar(near)
        self.kind=choice(h,ra.FIELDS)
        self.order=choice(h,['ReIm','ReXYZ'])
        self.order.setToolTip('ReIm • Xre Xim Yre Yim Zre Zim\nReXYZ • Xre Yre Zre Xim Yim Zim')
        self.btn(h,'Mở ASCII / CSV',self.open_field)
        self.btn(h,'Mẫu trường',self.sample_field)
        self.plane=choice(h,ra.PLANES)
        self.level=choice(h,[])
        self.level.setMinimumWidth(95)
        self.arrows=check(h,'Vector',True)
        self.instant=check(h,'Theo pha')
        self.btn(h,'Vẽ',self.render)
        h=bar(near)
        self.cmap=choice(h,['viridis','turbo','inferno','plasma','coolwarm','cividis'])
        self.alpha=num(h,'Độ đục %',95,1,100,0)
        self.manual=check(h,'Thang cố định')
        self.minimum=num(h,'Min',0,-1e18,1e18,6)
        self.maximum=num(h,'Max',1,-1e18,1e18,6)
        self.phasebox=num(h,'Pha °',0,0,360,1)
        h=bar(far)
        self.pol=choice(h,['P45','M45'])
        self.btn(h,'Mở FFS cho phân cực này',self.open_far)
        self.freq=choice(h,[])
        self.qty=choice(h,ra.QUANTITIES)
        self.style=choice(h,['2D • AZ / EL','Polar','3D'])
        self.az=num(h,'φ AZ °',0,-360,360)
        self.floor=num(h,'Dải dB',40,5,150,0)
        self.btn(h,'Vẽ',self.render)
        self.stats=QLabel()
        self.stats.setWordWrap(True)
        self.stats.setStyleSheet('background:#e3f3f4;color:#11435a;padding:8px')
        far.addWidget(self.stats)
        self.canvases=[]
        for lay in (near,far):
            canvas=FigureCanvasQTAgg(Figure(figsize=(9,4.5),tight_layout=True))
            self.canvases.append(canvas)
            lay.addWidget(NavigationToolbar2QT(canvas,self))
            lay.addWidget(canvas,1)
        h=bar(base)
        self.btn(h,'P45 • FFS',lambda:self.open_far(45))
        self.btn(h,'M45 • FFS',lambda:self.open_far(-45))
        self.btn(h,'Touchstone',lambda:self.open_net(False))
        self.unit=choice(h,['GHz','MHz','kHz','Hz'])
        self.btn(h,'S từ CST',lambda:self.open_net(True))
        self.btn(h,'Đánh giá',self.evaluate)
        self.btn(h,'Xuất CSV',self.export_table)
        self.btn(h,'Đối chiếu CST',self.compare)
        self.limits={}
        for i,(key,v) in enumerate(ra.DEFAULT.items()):
            if i%6==0: h=bar(base)
            self.limits[key]=num(h,key,v,-1000,1000,3)
            self.limits[key].valueChanged.connect(self.invalidate)
        self.source=QLabel()
        self.source.setWordWrap(True)
        base.addWidget(self.source)
        self.table=QTableWidget()
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        base.addWidget(self.table,1)
        self.summary_plot=FigureCanvasQTAgg(Figure(figsize=(9,2.2),tight_layout=True))
        self.summary_plot.setMinimumHeight(145)
        base.addWidget(self.summary_plot,1)
        note=QLabel('PASS theo từng mẫu FFS • S11/S22/S21 nội suy từ S phức • XPD tại 0° • FBR và SLL theo lát AZ co-pol. N/A = thiếu dữ liệu, OUT = ngoài dải.')
        note.setWordWrap(True)
        base.addWidget(note)
        self.media=QWidget()
        h=QHBoxLayout(self.media)
        h.setContentsMargins(0,0,0,0)
        self.play=self.btn(h,'Phát',self.toggle)
        self.frames=num(h,'Khung',24,8,90,0)
        self.fps=num(h,'FPS',12,1,30,0)
        h.addStretch()
        self.btn(h,'Xuất PNG',self.png)
        self.btn(h,'Xuất GIF / MP4',self.movie)
        layout.addWidget(self.media)
        self.status=QLabel('Mở tệp CST đã xuất hoặc chọn mẫu. Các mẫu là dữ liệu tổng hợp.')
        self.status.setStyleSheet('background:#103048;color:#e4f5fa;padding:8px')
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.plane.currentIndexChanged.connect(lambda _:self.slices())
        self.pol.currentIndexChanged.connect(lambda _:self.frequencies())
        self.tabs.currentChanged.connect(self.tab_changed)
        self.style.currentIndexChanged.connect(lambda _:self.stop())
        self.kind.currentIndexChanged.connect(lambda _:self.reset_field())
        self.az.valueChanged.connect(self.invalidate)
        self.phasebox.valueChanged.connect(self.set_phase)
        self.plane.activated.connect(lambda _:self.call(self.render))
        for w in (self.qty,self.style,self.freq,self.level,self.cmap):
            w.activated.connect(lambda _:self.call(self.render))
        for w in (self.arrows,self.instant):
            w.clicked.connect(lambda _:self.call(self.render))

    def btn(self,h,title,fn):
        b=QPushButton(title)
        b.setAutoDefault(False)
        b.clicked.connect(lambda _:self.call(fn))
        h.addWidget(b)
        return b

    def call(self,fn):
        try: fn()
        except Exception as exc:
            self.stop()
            self.status.setText(str(exc))
            QMessageBox.warning(self,'UAD 1.9.4',str(exc))

    def stop(self):
        self.timer.stop()
        self.play.setText('Phát')

    def reject(self):
        self.stop()
        if not self.busy: super().reject()

    def closeEvent(self,event):
        self.stop()
        if self.busy: event.ignore()
        else: super().closeEvent(event)

    def invalidate(self,*args):
        self.rows=[]
        self.table.setRowCount(0)
        self.summary_plot.figure.clear()
        self.summary_plot.draw_idle()

    def reset_field(self):
        self.stop()
        self.field=None
        self.level.clear()
        self.canvases[0].figure.clear()
        self.canvases[0].draw_idle()
        self.status.setText('Chọn đúng loại trường rồi mở tệp hoặc mẫu tương ứng.')

    def clear(self):
        self.reset_field()
        self.demo_active=False
        self.bank.clear()
        self.paths.clear()
        self.net=None
        self.source.clear()
        self.stats.clear()
        self.canvases[1].figure.clear()
        self.canvases[1].draw_idle()
        self.frequencies()
        self.invalidate()
        self.status.setText('Đã xóa dữ liệu khỏi bộ xem.')

    def tab_changed(self,index):
        self.stop()
        self.media.setVisible(index!=2)
        self.call(self.evaluate if index==2 else self.render)

    def sample_field(self):
        self.order.setCurrentIndex(0)
        self.read_field(DEMO/(EXAMPLES[self.kind.currentText()]+'.csv'))

    def demo(self):
        self.clear()
        self.demo_active=True
        for k,w in self.limits.items(): w.setValue(ra.DEFAULT[k])
        self.az.setValue(0)
        for p,name in [(45,'P45.ffs'),(-45,'M45.ffs')]:
            self.bank[p]=ra.spheres(DEMO/name)
            self.paths[p]='Mẫu '+name
        self.net=touchstone(DEMO/'panel.s2p')
        self.paths['S']='Mẫu panel.s2p'
        self.frequencies()
        self.tabs.setCurrentIndex(2)
        self.evaluate()

    def open_field(self):
        name=QFileDialog.getOpenFileName(self,'Một tần số • tọa độ mm',str(self.root),'ASCII (*.txt *.csv *.dat);;All (*)')[0]
        if name: self.read_field(name)

    def read_field(self,name):
        self.stop()
        self.field=ra.field_file(name,self.order.currentText())
        self.instant.setChecked(False)
        self.instant.setEnabled(self.field.phasor)
        self.arrows.setEnabled(self.field.vector)
        self.plane.setCurrentText(min(ra.PLANES,key=lambda p:len(self.field.levels(p))))
        self.slices()
        self.render()

    def slices(self):
        self.level.clear()
        if self.field is None: return
        plane=self.plane.currentText()
        levels=self.field.levels(plane)
        self.level.addItems([f'{"XYZ"[ra.PLANES[plane][2]]}={v:g}' for v in levels])
        self.level.setCurrentIndex(int(np.argmin(abs(levels))))

    def sign(self): return 45 if self.pol.currentIndex()==0 else -45

    def frequencies(self):
        self.stop()
        self.freq.clear()
        self.freq.addItems([f'{s.r.GHz:g} GHz' for s in self.bank.get(self.sign(),[])])
        if self.tabs.currentIndex()==1: self.call(self.render)

    def open_far(self,p=None):
        p=self.sign() if p is None else p
        name=QFileDialog.getOpenFileName(self,f'{p:+}° • FFS 3.0',str(self.root),'FFS (*.ffs *.FFS)')[0]
        if not name: return
        data=ra.spheres(name)
        self.drop_demo()
        self.bank[p]=data
        self.paths[p]=Path(name).name
        self.invalidate()
        self.frequencies()
        if self.tabs.currentIndex()==2: self.evaluate()

    def drop_demo(self):
        if self.demo_active: self.clear()

    def open_net(self,project):
        name=QFileDialog.getOpenFileName(self,'Cổng 1=P45, 2=M45',str(self.root),
            'CST (*.cst)' if project else 'Touchstone (*.s*p *.ts *.S*P)')[0]
        if not name: return
        net=cst(name,self.unit.currentText()) if project else touchstone(name)
        self.drop_demo()
        self.net=net
        self.paths['S']=Path(name).name
        self.invalidate()
        self.evaluate()

    def evaluate(self):
        self.source.setText('    •    '.join(f'{k} / {v}' for k,v in self.paths.items()) or 'Mở FFS cho từng phân cực và mạng S.')
        self.invalidate()
        limits={k:w.value() for k,w in self.limits.items()}
        self.rows=[ra.assess(s,p,self.az.value(),self.net,limits) for p in (45,-45) for s in self.bank.get(p,[])]
        self.rows.sort(key=lambda r:(r['GHz'],-r['pol']))
        self.show_data(self.table,self.rows,['GHz','pol','status','failed','missing']+ra.KEYS[2:],
                       ['GHz','Pol °','Kết quả','Không đạt','Thiếu']+LABELS[2:])
        if self.rows:
            panels=self.summary_plot.figure.subplots(1,3)
            for ax,(name,label,low,high) in zip(panels,[
              ('gain','Gain (dBi)',limits['gain_min'],limits['gain_max']),
              ('AZ_HPBW','AZ HPBW (°)',limits['az_min'],limits['az_max']),
              ('squint','Squint (°)',-limits['squint'],limits['squint'])]):
                ax.axhspan(low,high,color='#e0f4ec')
                for pol,col,marker in [(45,'#08778a','o'),(-45,'#c76119','x')]:
                    sub=[r for r in self.rows if r['pol']==pol]
                    if sub:
                        ax.plot([r['GHz'] for r in sub],[r[name] for r in sub],marker=marker,
                                color=col,label=f'{pol:+}°',linestyle='-' if pol==45 else '--')
                ax.set(xlabel='GHz',ylabel=label)
                ax.grid(alpha=.2)
            panels[0].legend(fontsize=8)
            self.summary_plot.draw_idle()
        self.status.setText('   •   '.join(f"{k}   {sum(r['status']==k for r in self.rows)}" for k in ['PASS','FAIL','N/A','OUT'])+
                            f'    |    φ AZ = {self.az.value():g}°    |    Chưa kết luận liên tục trên toàn dải.')

    @staticmethod
    def show_data(table,rows,keys,labels):
        table.setColumnCount(len(keys))
        table.setHorizontalHeaderLabels(labels)
        table.setRowCount(len(rows))
        for i,r in enumerate(rows):
            for j,k in enumerate(keys):
                v=fmt(r[k])
                item=QTableWidgetItem(v)
                if k=='status':
                    item.setBackground(QColor({'PASS':'#c2efde','FAIL':'#ffd7cc'}.get(v,'#e1e9f1')))
                    item.setForeground(QColor('#163456'))
                table.setItem(i,j,item)

    def export_table(self):
        self.evaluate()
        path=QFileDialog.getSaveFileName(self,'Bảng chỉ tiêu',str(self.root/'panel.csv'),'CSV (*.csv)')[0]
        if path: ra.save_csv(path,self.rows)

    def compare(self):
        self.evaluate()
        path=QFileDialog.getOpenFileName(self,'CSV đối chiếu có GHz, pol và chỉ tiêu CST',str(self.root),'CSV (*.csv)')[0]
        if not path: return
        rows=ra.compare(self.rows,path)
        d=QDialog(self)
        d.setWindowTitle('Sai lệch UAD − CST')
        d.resize(830,530)
        box=QVBoxLayout(d)
        table=QTableWidget()
        table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.show_data(table,rows,list(rows[0]),list(rows[0]))
        box.addWidget(table)
        def save():
            name=QFileDialog.getSaveFileName(d,'Sai lệch',str(self.root/'delta.csv'),'CSV (*.csv)')[0]
            if name: ra.save_csv(name,rows)
        self.btn(box,'Xuất CSV',save)
        d.exec()
        d.deleteLater()

    def render(self):
        index=self.tabs.currentIndex()
        if index==2: return
        canvas=self.canvases[index]
        fig=canvas.figure
        fig.clear()
        if index==0 and self.field is not None: self.draw_field(fig)
        elif index==1 and self.bank.get(self.sign()): self.draw_pattern(fig)
        else:
            self.stats.clear()
            self.status.setText('Chọn tệp tương ứng hoặc mở dữ liệu mẫu.')
        canvas.draw_idle()

    def draw_field(self,fig):
        plane=self.plane.currentText()
        phase=self.phase if self.instant.isChecked() else None
        xy,mag,vec,level=self.field.section(plane,self.level.currentIndex(),phase)
        ax=fig.subplots()
        opts=dict(cmap=self.cmap.currentText(),alpha=self.alpha.value()/100)
        if self.manual.isChecked():
            if self.maximum.value()<=self.minimum.value(): raise ValueError('Max phải lớn hơn Min.')
            opts.update(vmin=self.minimum.value(),vmax=self.maximum.value())
        elif self.field.vector:
            opts.update(vmin=0,vmax=max(np.linalg.norm(self.field.data,axis=1).max(),1e-30))
        x,y=xy.T
        u,v=np.unique(x),np.unique(y)
        if len(u)*len(v)==len(x):
            data=mag[np.lexsort((x,y))].reshape(len(v),len(u))
            plot=ax.pcolormesh(u,v,data,shading='nearest',**opts)
        else:
            plot=ax.scatter(x,y,c=mag,s=14,**opts)
        if self.arrows.isChecked() and vec is not None:
            subset=slice(None,None,max(1,int(np.ceil(len(x)/420))))
            ax.quiver(x[subset],y[subset],*vec[subset].T,color='#132e45',edgecolor='white',
                      linewidth=.25,width=.004,angles='xy',scale=max(np.linalg.norm(self.field.data,axis=1).max(),1e-20)*21)
        kind=self.kind.currentText()
        fig.colorbar(plot,ax=ax,label=ra.FIELDS[kind],pad=.03)
        ax.set_aspect('equal')
        ax.set(xlabel=plane[0]+' (mm)',ylabel=plane[1]+' (mm)',
               title=f'{kind}   /   {plane}   /   {self.level.currentText()} mm   /   '+('Biên độ' if phase is None else f'{phase:.0f}°'))
        self.status.setText(f'{self.field.name}    •    {len(x)} mẫu    •    Min {mag.min():.5g}    •    Max {mag.max():.5g} {ra.FIELDS[kind]}    •    Vector hiển thị thành phần trong mặt phẳng.')

    def draw_pattern(self,fig):
        pol=self.sign()
        s=self.bank[pol][self.freq.currentIndex()]
        az=self.az.value()
        kind=self.qty.currentText()
        pat=s.pattern(kind,pol)
        ar=kind=='Axial ratio'
        limit=self.floor.value()
        units='dB' if ar else 'dBi'
        if not np.any(np.isfinite(pat.power)): raise ValueError('Không có mẫu phân cực hợp lệ.')
        top=limit if ar else float(ra.db(np.nanmax(pat.power)))
        floor=0 if ar else top-limit
        label=f'{kind} ({units})   /   {s.r.GHz:g} GHz   /   {pol:+}°'
        style=self.style.currentIndex()
        if style==2:
            ax=fig.add_subplot(111,projection='3d')
            x,y,z,p=pat.mesh()
            d=ra.db(p)
            norm=colors.Normalize(floor,top,clip=True)
            radius=np.clip((d-floor)/limit,0,1)
            from matplotlib import colormaps
            cmap=colormaps['turbo']
            ax.plot_surface(x*radius,y*radius,z*radius,facecolors=cmap(norm(d)),shade=False,
                            rcount=70,ccount=90,linewidth=0,antialiased=True)
            ax.set_box_aspect((1,1,1))
            ax.set(xlabel='X',ylabel='Y',zlabel='Z',title=label)
            ax.view_init(elev=22,azim=-55+self.phase)
            fig.colorbar(cm.ScalarMappable(norm=norm,cmap=cmap),ax=ax,label=units,shrink=.7)
        else:
            ax=fig.add_subplot(111,projection='polar' if style else None)
            for angle,name,col in ((az,'AZ','#007889'),(az+90,'EL','#da7423')):
                vals=ra.db(pat.cut(angle))
                x=np.arange(len(vals))*360/len(vals)
                idx=np.argsort((x+180)%360-180)
                signed=((x[idx]+180)%360)-180
                t=np.r_[signed,180]
                levels=np.clip(np.r_[vals[idx],vals[idx[0]]],floor,top)
                ax.plot(np.deg2rad(t) if style else t,levels,lw=1.8,label=f'{name}  φ={angle:g}°',color=col)
            ax.set_ylim(floor,top)
            if style:
                ax.set_theta_zero_location('N')
                ax.set_theta_direction(-1)
                ax.set_rorigin(floor)
                ax.legend(loc='upper left',bbox_to_anchor=(1.05,1))
            else:
                ax.set(xlim=(-180,180),xlabel='Góc có dấu (°)',ylabel=units)
                ax.set_xticks(np.arange(-180,181,30))
                ax.legend()
            ax.set_title(label)
            ax.grid(alpha=.3)
        m=s.metrics(pol,az)
        self.stats.setText('    •    '.join(f'{title} {fmt(m[k])}' for k,title in zip(
            ('gain','realized','directivity','radiation_pct','total_pct','AZ_HPBW','EL_HPBW','FBR','XPD','squint','downtilt'),
            ('G dBi','Gr dBi','D dBi','η rad %','η tot %','AZ °','EL °','FBR dB','XPD dB','Squint °','Tilt °'))))
        self.status.setText(f'{self.paths[pol]}    •    Chỉ tiêu búp sóng theo co-pol    •    Bước θ {s.r.Delta_theta_deg:g}°  /  φ {s.r.Delta_phi_deg:g}°    •    Trục chính +Z.')

    def set_phase(self,value):
        self.phase=value
        if self.tabs.currentIndex()==0 and self.instant.isChecked(): self.call(self.render)

    def ready(self):
        if self.tabs.currentIndex()==0:
            if self.field is None: raise ValueError('Mở dữ liệu trường.')
        elif not self.bank.get(self.sign()): raise ValueError('Nạp FFS cho phân cực hiện tại.')

    def animate_mode(self):
        self.ready()
        if self.tabs.currentIndex()==0:
            if not self.field.phasor: raise ValueError('Quét pha cần 6 cột thành phần trường phức.')
            self.instant.setChecked(True)
        elif self.style.currentIndex()!=2 and self.freq.count()<2:
            self.style.setCurrentIndex(2)

    def toggle(self):
        if self.timer.isActive():
            self.stop()
            return
        self.animate_mode()
        self.timer.start(round(1000/self.fps.value()))
        self.play.setText('Dừng')

    def frame(self,i,n):
        self.phase=i*360/n
        self.phasebox.blockSignals(True)
        self.phasebox.setValue(self.phase)
        self.phasebox.blockSignals(False)
        if self.tabs.currentIndex()==1 and self.style.currentIndex()!=2:
            self.freq.setCurrentIndex(min(self.freq.count()-1,int(i*self.freq.count()/n)))
        self.render()

    def advance(self):
        n=int(self.frames.value())
        self.frame((round(self.phase*n/360)+1)%n,n)

    def png(self):
        self.stop()
        self.ready()
        self.render()
        name=QFileDialog.getSaveFileName(self,'Ảnh',str(self.root/'view.png'),'PNG (*.png)')[0]
        if name: self.canvases[self.tabs.currentIndex()].figure.savefig(name,dpi=180)

    def encode(self,path,n,fps,progress=None):
        from uuid import uuid4
        self.stop()
        self.animate_mode()
        path=Path(path)
        temp=path.with_name(uuid4().hex+path.suffix)
        fig=self.canvases[self.tabs.currentIndex()].figure
        movie=writer(path,fps)
        try:
            with movie.saving(fig,str(temp),dpi=76):
                for i in range(n):
                    self.frame(i,n)
                    movie.grab_frame()
                    if progress and not progress(i+1): return False
            temp.replace(path)
            return True
        finally:
            temp.unlink(missing_ok=True)

    def movie(self):
        self.stop()
        self.animate_mode()
        name=QFileDialog.getSaveFileName(self,'Hoạt ảnh',str(self.root/'animation.gif'),'GIF (*.gif);;MP4 (*.mp4)')[0]
        if not name: return
        n=int(self.frames.value())
        progress=QProgressDialog('Đang kết xuất…','Hủy',0,n,self)
        progress.setWindowModality(Qt.WindowModal)
        progress.setAutoReset(False)
        progress.show()
        def update(v):
            progress.setValue(v)
            QApplication.processEvents()
            return not progress.wasCanceled()
        self.busy=True
        try:
            done=self.encode(name,n,int(self.fps.value()),update)
            self.status.setText('Đã lưu '+name if done else 'Đã hủy xuất.')
        finally:
            self.busy=False
            progress.close()
            progress.deleteLater()
