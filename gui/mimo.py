from pathlib import Path
from datetime import datetime
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QFormLayout,QLabel,QComboBox,
    QCheckBox,QSpinBox,QDoubleSpinBox,QPushButton,QTableWidget,QTableWidgetItem,QHeaderView,
    QTabWidget,QMessageBox,QFileDialog,QAbstractItemView,QWidget)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from gui.array_pro import draw_layout
from antennas.mimo import Design,CATALOG,LAYOUTS,collisions,load,save_record
from cst_engine.pdf_generation import submit,new_path


class MimoDialog(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4  •  MIMO Designer")
        self.resize(1130,745)
        outer=QVBoxLayout(self)
        header=QLabel("MIMO Designer    /    Phần tử và cổng độc lập")
        header.setStyleSheet("background:#154b66;color:white;font-weight:bold;padding:12px;font-size:16px")
        outer.addWidget(header)
        row=QHBoxLayout()
        outer.addLayout(row,1)
        left=QWidget()
        left.setMinimumWidth(350)
        left.setMaximumWidth(410)
        row.addWidget(left)
        box=QVBoxLayout(left)
        form=QFormLayout()
        box.addLayout(form)
        self.snapshot=None
        self.kind=QComboBox()
        self.kind.setMaxVisibleItems(18)
        self.kind.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.kind.setMinimumContentsLength(19)
        for key,title in CATALOG.items():
            self.kind.addItem(title,key)
        form.addRow("Phần tử",self.kind)
        from gui.rf_materials import select
        self.sub=select(form,"Đế PCB")
        self.metal=select(form,"Kim loại",True)
        self.sub.currentIndexChanged.connect(self.dirty)
        self.metal.currentIndexChanged.connect(self.dirty)
        self.count=QSpinBox()
        self.count.setRange(2,16)
        form.addRow("Số phần tử",self.count)
        self.layout_choice=QComboBox()
        self.layout_choice.addItems(LAYOUTS)
        form.addRow("Bố trí",self.layout_choice)
        self.fields={}
        for k,label,lo,hi in [('center','f₀ (GHz)',.1,60),('low','f min (GHz)',.1,60),('high','f max (GHz)',.1,60),('pitch','Bước tâm (mm)',.01,10000),('ohms','Z cổng (Ω)',1,1000)]:
            w=QDoubleSpinBox()
            w.setDecimals(6)
            w.setRange(lo,hi)
            w.setSingleStep(.1 if hi==60 else 1)
            form.addRow(label,w)
            self.fields[k]=w
        self.alt=QCheckBox("Xoay xen kẽ 0° / 90° quanh Z")
        box.addWidget(self.alt)
        self.table=QTableWidget(0,3)
        self.table.setHorizontalHeaderLabels(["X (mm)","Y (mm)","Góc (°)"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        box.addWidget(self.table,1)
        self.tabs=QTabWidget()
        row.addWidget(self.tabs,1)
        self.views=[]
        for title in ["Mặt bằng XY","Mô hình 3D","Khoảng cách tâm"]:
            canvas=PreviewCanvas(Figure(figsize=(5,4)))
            self.tabs.addTab(canvas,title)
            self.views.append(canvas)
        self.status=QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.PlainText)
        outer.addWidget(self.status)
        note=QLabel("Cross dipole có hai cổng mỗi phần tử (+45° rồi −45°). Khoảng cách hình học chưa cho biết độ cách ly. Kiểm tra Sij trong CST sau khi chạy solver.")
        note.setWordWrap(True)
        outer.addWidget(note)
        bar=QHBoxLayout()
        outer.addLayout(bar)
        def btn(title,fn):
            b=QPushButton(title)
            b.setAutoDefault(False)
            b.clicked.connect(fn)
            bar.addWidget(b)
            return b
        btn("Mở mimo.json…",self.open_design)
        btn("Nhập anten JSON…",self.import_element)
        btn("Phân tích MIMO…",self.analysis)
        btn("Cập nhật mô hình",self.refresh)
        bar.addStretch()
        self.export_button=btn("Xuất bộ thiết kế…",self.export)
        self.send=btn("Tạo dự án CST…",self.generate)
        self.send.setStyleSheet("background:#146b74;color:white;padding:7px")
        btn("Đóng",self.reject)
        self.loading=False
        for w in [self.count,*self.fields.values()]:
            w.valueChanged.connect(self.dirty)
        self.kind.currentIndexChanged.connect(self.switch_kind)
        self.layout_choice.currentIndexChanged.connect(self.dirty)
        self.alt.toggled.connect(self.dirty)
        self.restore(Design())

    def switch_kind(self,*_):
        if not self.loading:
            self.snapshot=None
            self.dirty()

    def analysis(self):
        from gui.mimo_analysis import Analyzer
        from antennas.library import CROSS
        dialog=Analyzer(self.host,self.count.value()*(2 if self.kind.currentData()==CROSS else 1))
        dialog.z.setValue(self.fields['ohms'].value())
        dialog.exec()
        dialog.deleteLater()

    def import_element(self):
        from antennas.arrays.element import from_file
        file,_=QFileDialog.getOpenFileName(self,"Thiết kế anten UAD",str(self.root),"JSON (*.json)")
        if file:
            try:
                e=from_file(file)
                f=e.frequency
                pitch=max(e.bounds[1][:2]-e.bounds[0][:2])*1.15
                self.restore(Design(kind=e.key,center=f,low=max(.1,f*.9),high=min(60,f*1.1),
                                    pitch=min(10000,max(1,pitch)),snapshot=e.snapshot))
            except Exception as exc:
                QMessageBox.warning(self,"Nhập anten",str(exc))

    def dirty(self,*_):
        if self.loading:
            return
        manual=self.layout_choice.currentIndex()==3
        self.alt.setEnabled(not manual)
        self.fields['pitch'].setEnabled(not manual)
        for i in range(self.table.rowCount()):
            for j in range(3):
                self.table.cellWidget(i,j).setEnabled(manual)
        if manual and self.table.rowCount()!=self.count.value():
            self.populate(self.coords_for_count())
        self.send.setEnabled(False)
        self.export_button.setEnabled(False)
        self.status.setText("Thông số đã thay đổi. Bấm Cập nhật mô hình trước khi xuất.")

    def coords_for_count(self):
        rows=self.positions()[:self.count.value()]
        while len(rows)<self.count.value():
            rows.append([(rows[-1][0] if rows else 0)+self.fields['pitch'].value(),0,0])
        return rows

    def positions(self):
        return [[self.table.cellWidget(i,j).value() for j in range(3)] for i in range(self.table.rowCount())]

    def populate(self,coords):
        self.table.setRowCount(0)
        self.table.setRowCount(len(coords))
        for i,row in enumerate(coords):
            self.table.setVerticalHeaderItem(i,QTableWidgetItem(f"E{i+1}"))
            for j,x in enumerate(row):
                w=QDoubleSpinBox()
                lim=360 if j==2 else 100000
                w.setRange(-lim,lim)
                w.setDecimals(6)
                w.setButtonSymbols(QDoubleSpinBox.NoButtons)
                w.setValue(float(x))
                w.setEnabled(self.layout_choice.currentIndex()==3)
                w.valueChanged.connect(self.dirty)
                self.table.setCellWidget(i,j,w)

    def restore(self,d):
        self.loading=True
        try:
            from gui.rf_materials import choose
            choose(self.sub,d.substrate)
            choose(self.metal,d.metal)
            self.snapshot=d.snapshot
            self.kind.setCurrentIndex(self.kind.findData(d.kind))
            self.count.setValue(d.count)
            self.layout_choice.setCurrentIndex(LAYOUTS.index(d.layout))
            self.alt.setChecked(d.alternate)
            for k,w in self.fields.items():
                w.setValue(getattr(d,k))
            self.populate(d.coords())
        finally:
            self.loading=False
        self.dirty()
        self.refresh()

    def current(self):
        return Design(substrate=self.sub.currentData(),metal=self.metal.currentData(),snapshot=self.snapshot,kind=self.kind.currentData(),count=self.count.value(),layout=LAYOUTS[self.layout_choice.currentIndex()],
                      alternate=self.alt.isChecked(),positions=self.positions() if self.layout_choice.currentIndex()==3 else (),
                      **{k:w.value() for k,w in self.fields.items()})

    def refresh(self):
        self.dirty()
        try:
            d=self.current()
            arr,e=d.build()
            hits=collisions(arr,e)
            self.populate(d.coords())
            canvas=self.views[0]
            fig=canvas.figure
            fig.clear()
            ax=fig.add_subplot()
            for i,(r,xyz) in enumerate(zip(arr.frames,arr.xyz),1):
                for part in e.parts:
                    pts=part.vertices@r.T+xyz
                    from shapely.geometry import MultiPoint
                    poly=MultiPoint(pts[:,:2]).convex_hull
                    if poly.geom_type=="Polygon":
                        ax.fill(*poly.exterior.xy,color="#e16b40" if any(i in h for h in hits) else "#24867b" if part.dielectric else "#ce963b",alpha=.38)
                ax.text(*xyz[:2],f"E{i}",ha="center",va="center",weight="bold")
                for ends in e.ports:
                    tip=ends@r.T+xyz
                    ax.plot(*tip[:,:2].T,"o-",color="#ae2550",ms=4)
            ax.set(aspect='equal',xlabel="X (mm)",ylabel="Y (mm)",title="Vị trí phần tử và cổng cấp (đỏ)")
            ax.grid(alpha=.2)
            fig.tight_layout()
            canvas.draw_idle()
            draw_layout(self.views[1].figure,arr,e)
            self.views[1].draw_idle()
            dist=np.linalg.norm(arr.xyz[:,None]-arr.xyz[None,:],axis=2)
            fig=self.views[2].figure
            fig.clear()
            ax=fig.add_subplot()
            im=ax.imshow(dist,cmap="Blues")
            labels=[f"E{i+1}" for i in range(d.count)]
            ax.set_xticks(range(d.count),labels)
            ax.set_yticks(range(d.count),labels)
            for (i,j),v in np.ndenumerate(dist):
                ax.text(j,i,f"{v:.1f}",ha="center",va="center",fontsize=7 if d.count>8 else 9,color="white" if v>dist.max()*.6 else "#162c41")
            fig.colorbar(im,ax=ax,label="mm")
            fig.tight_layout()
            self.views[2].draw_idle()
            nearest=dist[np.triu_indices(d.count,1)].min()
            self.status.setText(f"{d.count} phần tử • {d.count*len(e.ports)} cổng  •  {d.low:g}–{d.high:g} GHz  •  Khoảng cách tâm nhỏ nhất {nearest:.3f} mm ({nearest*d.center/299.792458:.3f} λ₀)")
            if hits:
                self.status.setText("Cần tách bao hình học đang chạm hoặc chồng nhau giữa "+", ".join(f"E{i}–E{j}" for i,j in hits[:6]))
                return
            self.send.setEnabled(True)
            self.export_button.setEnabled(True)
        except Exception as exc:
            self.status.setText(str(exc))

    def open_design(self):
        file,_=QFileDialog.getOpenFileName(self,"Mở MIMO",str(self.root),"JSON (*.json)")
        if file:
            try:
                self.restore(load(file))
            except Exception as exc:
                QMessageBox.warning(self,"MIMO",str(exc))

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Chọn thư mục cha",str(self.root))
        if folder:
            try:
                target=Path(folder)/datetime.now().strftime("MIMO_%Y%m%d_%H%M%S_%f")
                self.status.setText("Đã xuất "+str(self.current().export(target)))
            except Exception as exc:
                QMessageBox.warning(self,"MIMO",str(exc))

    def generate(self):
        file,_=QFileDialog.getSaveFileName(self,"Tạo dự án mới",str(self.root/"MIMO.cst"),"CST (*.cst)")
        if not file:
            return
        try:
            d=self.current()
            target=new_path(file)
            if QMessageBox.question(self,"CST",f"Tạo {target} với {d.count*len(d.radiator().ports)} cổng độc lập? Solver chưa chạy.",QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:
                return
            result=submit(self.host.vba_engine,d.plan(),target,self.root/"mimo",self.status.setText,save_record=save_record)
            self.status.setText(result['warning'] or str(result['project']))
        except Exception as exc:
            QMessageBox.warning(self,"CST",str(exc))
        finally:
            self.host.sync()
