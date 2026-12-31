from datetime import datetime
from pathlib import Path
from dataclasses import asdict
import json
import numpy as np
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QWidget,QFormLayout,QLabel,
    QScrollArea,QDoubleSpinBox,QPushButton,QTabWidget,QFileDialog,QMessageBox)
from matplotlib.figure import Figure
from gui.qt_canvas import PreviewCanvas
from cst_engine.pdf_generation import submit,new_path
from simulation.divider import Divider,save
from results.mimo import db,touchstone

LABELS=dict(f="f₀ (GHz)",share="Công suất P2 (%)",z="Z cổng (Ω)",er="εr",loss="tan δ",h="Dày đế",t="Dày đồng",
    lead="Đoạn đầu cổng",pitch="Khoảng cách nhánh",margin="Lề PCB",resistor="R cách ly (Ω)",
    w2="W nhánh 2",l2="L nhánh 2",w3="W nhánh 3",l3="L nhánh 3",wm2="W phối hợp 2",lm2="L phối hợp 2",
    wm3="W phối hợp 3",lm3="L phối hợp 3")


class Designer(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle("UAD 1.9.4   •   Wilkinson Power Divider")
        self.resize(1160,770)
        layout=QVBoxLayout(self)
        head=QLabel("  WILKINSON     /     P1 vào   •   P2 và P3 ra   •   Hai đoạn phối hợp tải   •   Kích thước mm")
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
        from gui.rf_materials import PCB
        for k,label in LABELS.items():
            if k in ('f','lead','resistor'):
                h=QLabel(dict(f="01   Tỷ lệ chia và vật liệu",lead="02   PCB và cổng",resistor="03   Tinh chỉnh • 0 = tự tính")[k])
                h.setStyleSheet("background:#e3f0f1;color:#145363;padding:6px;font-weight:bold")
                form.addRow(h)
            w=QDoubleSpinBox()
            w.setDecimals(5)
            w.setRange(0,5000)
            if k=='share':
                w.setRange(5,95)
            w.setSingleStep(.01 if k in ['h','t','loss'] or k.startswith('w') else 1)
            w.setKeyboardTracking(False)
            w.valueChanged.connect(self.refresh)
            self.fields[k]=w
            form.addRow(label,w)
            if k=='loss':
                self.materials=PCB(form,self.fields,self.refresh)
        self.tabs=QTabWidget()
        body.addWidget(self.tabs,1)
        self.canvases=[]
        for name in ["PCB và kích thước","Ma trận S • Đối chiếu .s3p"]:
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
        for share in [50,60,70]:
            button(f"{share}/{100-share}",lambda pct=share:self.preset(pct))
        button("Mở JSON…",self.open_file)
        button("So sánh .s3p…",self.compare)
        button("Bỏ so sánh",self.clear)
        self.save=button("Xuất mẫu…",self.export)
        self.send=button("Dựng trên CST 2024…",self.generate)
        button("Đóng",self.reject)
        self.restore(Divider())

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            QMessageBox.warning(self,"Wilkinson",str(exc))

    def restore(self,d):
        self.busy=True
        for k,v in asdict(d).items():
            if k in self.fields:
                self.fields[k].setValue(v)
        self.materials.restore(d)
        self.busy=False
        self.refresh()

    def preset(self,pct):
        self.restore(Divider(**{k:w.value() for k,w in self.fields.items()
                                 if k in ('f','z','er','loss','h','t','lead','pitch','margin')},share=pct,**self.materials.values()))

    def refresh(self,*args):
        if self.busy:
            return
        self.save.setEnabled(False)
        self.send.setEnabled(False)
        for canvas in self.canvases:
            canvas.figure.clear()
            canvas.draw_idle()
        try:
            d=Divider(**{k:w.value() for k,w in self.fields.items()},**self.materials.values())
            board,cu,pads,ports=d.layout()
            sections,r=d.design()
            f,s=d.response()
            fig=self.canvases[0].figure
            ax,tbl=fig.subplots(2,1,height_ratios=[1.7,1])
            ax.fill(*board.exterior.xy,color="#c8e2d9")
            ax.fill(*cu.exterior.xy,color="#c7832a")
            ax.plot(*zip(*pads),'o-',color='#84295a',lw=2)
            ax.text(max(x for x,y in pads)+.6,0,f"{r:.2f} Ω",va='center',color='#84295a')
            for i,pt in enumerate(ports,1):
                ax.plot(*pt,'o',color='#124a72')
                ax.annotate('P'+str(i),pt,xytext=(0,7),textcoords="offset points",ha="center")
            x,y,u,v=board.bounds
            ax.set_aspect('equal')
            ax.set(title=f"PCB {u-x:.3f} × {v-y:.3f} mm    •    R cách ly giữa hai nhánh",xlabel='X (mm)',ylabel='Y (mm)')
            tbl.axis('off')
            rows=[[name,*[f"{sec[key]:.4f}" for key in ('width','length','z')]] for name,sec in zip(
                ['Đầu cổng','Nhánh P2','Phối hợp P2','Nhánh P3','Phối hợp P3'],sections)]
            table=tbl.table(cellText=rows,colLabels=["Đoạn","W (mm)","L (mm)","Z (Ω)"],loc='center',cellLoc='center',bbox=[.03,.03,.94,.94])
            table.auto_set_font_size(False)
            table.set_fontsize(9)
            for j in range(4):
                table[0,j].set_facecolor('#c8e2d9')
            fig=self.canvases[1].figure
            axes=fig.subplots(2,1)
            compare=self.measured is not None and np.isclose(self.measured.z,d.z)
            for ax,keys in zip(axes,[[(1,0),(2,0)],[(0,0),(1,1),(2,2),(1,2)]]):
                for i,j in keys:
                    label=f"S{i+1}{j+1}"
                    curve,=ax.plot(f,np.maximum(db(s[:,i,j]),-80),label=label)
                    if compare:
                        m=self.measured
                        ax.plot(m.f,np.maximum(db(m.s[:,i,j]),-80),'--',color=curve.get_color(),label=label+" file")
                ax.set(xlabel="GHz",ylabel="dB",ylim=(-80,2))
                ax.grid(alpha=.2)
                ax.axvline(d.f,color='#667788',ls=':')
                ax.legend(ncol=4,fontsize=8)
            axes[0].set_title("Đường truyền lý tưởng • Sàn −80 dB")
            for c in self.canvases:
                c.draw_idle()
            a,b=abs(s[140,1:,0])**2*100
            self.info.setText(f"Mục tiêu {d.share:g}/{100-d.share:g}   •   Tại {d.f:g} GHz so với công suất tới   •   P2 {a:.3f}%   •   P3 {b:.3f}%   •   R {r:.3f} Ω")
            notes=["Bỏ qua tổn hao, ký sinh và ghép điện từ. Các nút tỷ lệ đặt lại R, W và L tự động."]
            if min(x['width'] for x in sections)<.1:
                notes.append("Có nét dưới 0,1 mm. Kiểm tra khả năng gia công.")
            if self.measured is not None:
                notes.append("So sánh "+Path(self.measured.source).name if compare else "Ẩn file khác Z tham chiếu.")
            self.status.setText(" ".join(notes))
            self.active=d
            self.save.setEnabled(True)
            self.send.setEnabled(True)
        except Exception as exc:
            self.info.setText("Không thể dựng cấu hình này")
            self.status.setText(str(exc))

    def compare(self):
        file=QFileDialog.getOpenFileName(self,"Kết quả ba cổng",str(self.root),"Touchstone (*.s3p *.S3P)")[0]
        if file:
            net=touchstone(file)
            if net.n!=3:
                raise ValueError("Cần ma trận ba cổng.")
            self.measured=net
            self.refresh()
            self.tabs.setCurrentIndex(1)

    def clear(self):
        self.measured=None
        self.refresh()

    def open_file(self):
        path=QFileDialog.getOpenFileName(self,"Thiết kế Wilkinson",str(self.root),"JSON (*.json)")[0]
        if path:
            data=json.loads(Path(path).read_text(encoding='utf-8-sig'))
            if data.get('format')!='uad-wilkinson-185':
                raise ValueError("Chọn divider.json.")
            self.restore(Divider(**data['design']))

    def export(self):
        folder=QFileDialog.getExistingDirectory(self,"Nơi lưu",str(self.root))
        if folder:
            dest=self.active.export(Path(folder)/datetime.now().strftime("Wilkinson_%Y%m%d_%H%M%S_%f"))
            for canvas,name in zip(self.canvases,['pcb','curves']):
                canvas.figure.savefig(dest/(name+'.png'),dpi=160,bbox_inches="tight")
            self.status.setText(str(dest))

    def generate(self):
        path=QFileDialog.getSaveFileName(self,"Dự án mới",str(self.root/'Wilkinson.cst'),"CST (*.cst)")[0]
        if path:
            self.setEnabled(False)
            try:
                result=submit(self.host.vba_engine,self.active.plan(),new_path(path),self.root/'antenna_designs',self.status.setText,save_record=save)
                self.status.setText(result['warning'] or str(result['project']))
            finally:
                self.setEnabled(True)
                self.host.sync()
