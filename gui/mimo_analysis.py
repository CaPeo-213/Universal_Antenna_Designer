from pathlib import Path
from datetime import datetime
import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,
    QLineEdit,QSpinBox,QDoubleSpinBox,QFileDialog,QMessageBox,QApplication,QTabWidget)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from results import mimo


class Analyzer(QDialog):
    def __init__(self,host,expected=None):
        super().__init__(host)
        self.host=host
        self.expected=expected
        self.net=None
        self.setWindowTitle("UAD 1.9.4 • Phân tích MIMO")
        self.resize(1150,760)
        layout=QVBoxLayout(self)
        def row():
            h=QHBoxLayout()
            layout.addLayout(h)
            return h
        def btn(h,label,fn):
            b=QPushButton(label)
            b.setAutoDefault(False)
            b.clicked.connect(fn)
            h.addWidget(b)
            return b
        def spin(h,title,lo,hi,value,integer=False):
            h.addWidget(QLabel(title))
            w=QSpinBox() if integer else QDoubleSpinBox()
            if not integer:
                w.setDecimals(4)
            w.setRange(lo,hi)
            w.setValue(value)
            h.addWidget(w)
            return w
        h=row()
        btn(h,"Mở Touchstone…",lambda:self.open_file(False))
        btn(h,"Mở .cst…",lambda:self.open_file(True))
        btn(h,"Đọc dự án CST hiện tại",self.active)
        h.addStretch()
        h.addWidget(QLabel("Đơn vị CST"))
        self.unit=QComboBox()
        self.unit.addItems(["GHz","MHz","kHz","Hz"])
        h.addWidget(self.unit)
        self.run=spin(h,"Run ID",-1,1000000,-1,True)
        self.run.setSpecialValueText("Mặc định")
        self.z=spin(h,"Z CST (Ω)",.01,10000,50)
        self.source=QLabel("Mở ma trận S phức đầy đủ. Với CST, lưu kết quả trước khi đọc.")
        self.source.setTextFormat(Qt.PlainText)
        self.source.setWordWrap(True)
        layout.addWidget(self.source)
        h=row()
        self.i=spin(h,"Cổng i",1,2,1,True)
        self.j=spin(h,"Cổng j",1,2,2,True)
        h.addWidget(QLabel("Pha TARC (°)"))
        self.phase=QLineEdit()
        self.phase.setPlaceholderText("Để trống = đồng pha. Ví dụ 0,90,180,270")
        h.addWidget(self.phase,1)
        self.go=btn(h,"Tính lại",self.calculate)
        self.save=btn(h,"Xuất CSV + Touchstone…",self.export)
        h=row()
        self.limits=[spin(h,k,*v) for k,v in [('ECC ≤',(0,1,.5)),('DG ≥ dB',(0,10,9)),('TARC ≤ dB',(-300,0,-10)),('ΔMEG ≤ dB',(0,100,3)),('Cách ly ≥ dB',(0,300,15))]]
        self.tabs=QTabWidget()
        self.charts=[]
        for title in ('ECC • DG • TARC • MEG','S-parameter','Cách ly theo cặp'):
            c=PreviewCanvas(Figure(figsize=(8,5),layout='constrained'))
            self.tabs.addTab(c,title)
            self.charts.append(c)
        layout.addWidget(self.tabs,1)
        self.status=QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        note=QLabel("ECC, DG, MEG ước tính từ S cho anten tổn hao nhỏ, môi trường đẳng hướng không phân cực ưu tiên. TARC dùng biên độ bằng nhau. Ngưỡng là ví dụ, xét toàn dải đã nhập.")
        note.setWordWrap(True)
        layout.addWidget(note)
        for w in [self.i,self.j,*self.limits]:
            w.valueChanged.connect(self.dirty)
        self.phase.textChanged.connect(self.dirty)
        self.save.setEnabled(False)
        self.go.setEnabled(False)

    def dirty(self,*_):
        self.save.setEnabled(False)
        self.status.setText("Thông số đã thay đổi. Bấm Tính lại để cập nhật kết quả.")

    def active(self):
        path=self.host.controller.project_path
        if not path:
            QMessageBox.warning(self,"CST","Chưa có dự án đang mở trong UAD. Chọn Mở .cst để đọc file đã lưu sau batch.")
            return
        self.read(path,True)

    def open_file(self,is_cst):
        path,_=QFileDialog.getOpenFileName(self,"Đọc dữ liệu",str(self.host.project_dir),"CST (*.cst)" if is_cst else "Touchstone (*.s*p *.S*P *.ts *.TS)")
        if path:
            self.read(path,is_cst)

    def read(self,path,is_cst):
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            run=self.run.value()
            net=mimo.cst(path,self.unit.currentText(),None if run<0 else run,self.z.value()) if is_cst else mimo.touchstone(path)
            self.load_network(net)
        except Exception as exc:
            QMessageBox.warning(self,"Không đọc được ma trận S",str(exc))
        finally:
            QApplication.restoreOverrideCursor()

    def load_network(self,net):
        self.net=net
        msg=f"{net.n} cổng • {len(net.f)} điểm • {net.z:g} Ω • {net.source}"
        if self.expected and self.expected!=net.n:
            msg+=f" • Lưu ý thiết kế đang chọn có {self.expected} cổng."
        self.source.setText(msg)
        self.phase.clear()
        for w,v in [(self.i,1),(self.j,2)]:
            w.setMaximum(net.n)
            w.setValue(v)
        self.go.setEnabled(True)
        self.calculate()

    def calculate(self):
        self.save.setEnabled(False)
        try:
            i,j=self.i.value()-1,self.j.value()-1
            if i==j:
                raise ValueError("Chọn hai cổng khác nhau.")
            text=self.phase.text().strip()
            net=self.net
            r=mimo.evaluate(net,[float(x) for x in text.split(',')] if text else None)
            f=net.f
            lim=[w.value() for w in self.limits]
            ecc,dg,tarc=r['ecc'][:,i,j],r['dg'][:,i,j],r['tarc']
            a,b=r['meg'][:,i],r['meg'][:,j]
            vals=mimo.db(net.s)
            iso=-np.max(vals,axis=0)
            np.fill_diagonal(iso,np.nan)
            weakest=min(iso[i,j],iso[j,i])
            fig=self.charts[0].figure
            fig.clear()
            for ax,(title,y),limit in zip(fig.subplots(2,2).flat,[('ECC',ecc),('DG (dB)',dg),('TARC (dB)',tarc),('MEG (dB)',a)],lim):
                ax.plot(f,y,'.-' if len(f)<10 else '-',color='#147b80',label=f'P{i+1}')
                if title.startswith('MEG'):
                    ax.plot(f,b,'o-' if len(f)<10 else '--',color='#dd812b',label=f'P{j+1}')
                    ax.legend()
                else:
                    ax.axhline(limit,color='#b55a48',linestyle=':')
                ax.set(title=title,xlabel="GHz")
                ax.grid(alpha=.25)
            fig=self.charts[1].figure
            fig.clear()
            ax=fig.add_subplot()
            for x,y in [(i,i),(j,j),(i,j),(j,i)]:
                ax.plot(f,vals[:,x,y],'.-' if len(f)<10 else '-',label=f'S{x+1},{y+1}')
            ax.set(xlabel='GHz',ylabel='dB')
            ax.legend()
            ax.grid(alpha=.25)
            fig=self.charts[2].figure
            fig.clear()
            ax=fig.add_subplot()
            im=ax.imshow(iso,cmap='viridis')
            fig.colorbar(im,ax=ax,label="dB")
            ax.set_xticks(range(net.n),range(1,net.n+1))
            ax.set_yticks(range(net.n),range(1,net.n+1))
            ax.set(xlabel="Cổng phát j",ylabel="Cổng thu i",title="Cách ly thấp nhất trong dải • −max Sij (dB)")
            if net.n<=10:
                for x in range(net.n):
                    for y in range(net.n):
                        if x!=y:
                            ax.text(y,x,f"{iso[x,y]:.1f}",color="white",ha='center',va='center',bbox=dict(facecolor='black',alpha=.4,edgecolor='none'))
            for canvas in self.charts:
                canvas.draw_idle()
            worst=[max(ecc),min(dg),max(tarc),max(abs(a-b)),weakest]
            valid=np.isfinite([ecc,dg,tarc,a,b]).all()
            ok=all([worst[0]<=lim[0],worst[1]>=lim[1],worst[2]<=lim[2],worst[3]<=lim[3],worst[4]>=lim[4]])
            summary="Đạt" if ok else "Chưa đạt"
            if not valid:
                summary=f"Không kết luận • {np.count_nonzero(~np.isfinite(a) | ~np.isfinite(b))} điểm vi phạm thụ động hoặc có cổng không nhận công suất"
            else:
                summary+=" • "+"   |   ".join(f"{k} {v:.4g}" for k,v in zip(["ECC max","DG min","TARC max","ΔMEG max","Cách ly min"],worst))
            self.status.setText(f"P{i+1}/P{j+1} • TARC toàn mạng • "+summary)
            self.r=r
            self.save.setEnabled(True)
        except Exception as exc:
            self.status.setText(str(exc))

    def export(self):
        path=QFileDialog.getExistingDirectory(self,"Thư mục lưu",str(self.host.project_dir))
        if path:
            try:
                dest=mimo.export(self.net,self.r,Path(path)/datetime.now().strftime('MIMO_results_%Y%m%d_%H%M%S_%f'))
                QMessageBox.information(self,"MIMO",str(dest))
            except Exception as exc:
                QMessageBox.warning(self,"MIMO",str(exc))
