"""One persistent RF workspace. Embedded tools retain their original CST host."""
from pathlib import Path
import json
import re
from importlib import import_module
from datetime import datetime
import numpy as np
from PySide6.QtCore import Qt,QTimer
from PySide6.QtWidgets import (QDialog,QVBoxLayout,QHBoxLayout,QPushButton,QLabel,
    QStackedWidget,QScrollArea,QComboBox,QFileDialog,QMessageBox,QFrame,QWidget)
from results.mimo import Network,touchstone
from results.multiport import write_snp,pair

TOOLS={
    'ladder':('Mô phỏng mạch','rf_circuit','Designer'),
    'filter':('Bộ lọc RF','filters','FilterDialog'),
    'match':('Phối hợp trở kháng','matching','MatchingDialog'),
    'divider':('Bộ chia công suất','divider','Designer'),
    'coupler':('Coupler / Balun','coupler','Designer'),
    'array':('Mảng ±45°','array_pro','ArrayPro'),
    'feed':('Mạng cấp 1×8','feed','Designer'),
    'dual':('Phân cực kép','dual','Designer'),
    'mimo':('Thiết kế MIMO','mimo','MimoDialog'),
    'multi':('Mạng nhiều cổng','multiport','Analyzer'),
    'metrics':('Chỉ số MIMO','mimo_analysis','Analyzer'),
    'materials':('Vật liệu','material_dialog','MaterialDialog')
}


def filter_network(page):
    from simulation import filters
    f=filters.grid(**page.p)
    a,t,b=filters.response(f,page.stages,page.p['z0'])
    s=np.empty((len(f),2,2),complex)
    s[:,0,0],s[:,0,1],s[:,1,0],s[:,1,1]=a,t,t,b
    return Network(f/1000,s,'Bộ lọc LC lý tưởng',page.p['z0'])


def to_ladder(page,key):
    from simulation.rf_circuit import Ladder
    if key=='filter':
        from simulation import filters
        f=filters.grid(**page.p)/1000
        z=page.p['z0']
        rows=[(m+k,v,0) for m,l,c in page.stages for k,v in [('L',l),('C',c)] if v]
    else:
        _,settings,parts=page.record
        z=settings['ref']
        f=page.state[2]
        rows=[(m+k,v,0) for m,k,v in parts]
    if not rows or any(not 1e-7<=v<=1e6 for _,v,_ in rows):
        raise ValueError('Mạch trống hoặc giá trị ngoài phạm vi trình mô phỏng.')
    d=Ladder(rows,low=float(f[0]),high=float(f[-1]),points=min(5001,max(3,len(f))),
             z=z,include_pads=False)
    d.route()
    return d


class PanelView(QScrollArea):
    """Size the child once per viewport change, independent of chart size hints."""
    def resizeEvent(self,event):
        super().resizeEvent(event)
        panel=self.widget()
        if panel is not None:
            panel.resize(self.viewport().size().expandedTo(panel.minimumSize()))


class Workbench(QDialog):
    def __init__(self,host):
        super().__init__(host)
        self.host=host
        self.root=Path(host.project_dir)
        self.setWindowTitle('UAD 1.9.4   •   RF Workbench')
        self.setWindowFlags(self.windowFlags() | Qt.WindowMaximizeButtonHint)
        area=self.screen().availableGeometry()
        self.resize(min(1510,area.width()-20),min(940,area.height()-50))
        self.pages={}
        self.nav={}
        self.current=None
        self.networks=[]
        self.sequence=0
        main=QVBoxLayout(self)
        main.setContentsMargins(6,6,6,6)
        main.setSpacing(4)
        top=QHBoxLayout()
        main.addLayout(top)
        self.heading=QLabel('RF WORKBENCH')
        self.heading.setStyleSheet('background:#15475c;color:white;padding:7px 13px;font-weight:bold;')
        top.addWidget(self.heading)
        self.connection=QLabel()
        top.addWidget(self.connection)
        top.addStretch()
        self.connect_btn=self.button(top,'Kết nối CST',self.connect_host)
        self.button(top,'Mô phỏng CST',host.control_center)
        self.button(top,'Tính toán / GPU',host.compute_settings)
        self.button(top,'Về UAD',self.reject)
        bar=QHBoxLayout()
        main.addLayout(bar)
        self.button(bar,'Mở bộ / Touchstone…',self.open_file)
        self.button(bar,'Đọc CST…',self.open_cst)
        self.listing=QComboBox()
        self.listing.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.listing.setMinimumContentsLength(14)
        self.listing.setPlaceholderText('Kết quả trong phiên')
        bar.addWidget(self.listing,1)
        self.button(bar,'→ Mạng',lambda:self.route('multi'))
        self.button(bar,'→ MIMO',lambda:self.route('metrics'))
        self.button(bar,'Lưu bộ kết quả…',self.save_set)
        self.button(bar,'Bỏ mục',self.remove)
        body=QHBoxLayout()
        main.addLayout(body,1)
        side=QFrame()
        side.setObjectName('rfSide')
        side.setStyleSheet('''#rfSide {background:#edf4f5;border:1px solid #cedfe2}
        #rfSide QPushButton {border:none;text-align:left;padding:7px 9px;color:#153c50}
        #rfSide QPushButton:hover {background:#d5e7eb}
        #rfSide QPushButton:checked {background:#116779;color:white;font-weight:bold}
        #rfSide QLabel {color:#456676;font-size:11px;font-weight:bold;padding:5px}''')
        col=QVBoxLayout(side)
        col.setContentsMargins(4,4,4,4)
        col.setSpacing(2)
        for key,(title,_,_) in TOOLS.items():
            if key in ('ladder','array','multi','materials'):
                col.addWidget(QLabel(dict(ladder='MẠCH RF',array='ANTEN',multi='PHÂN TÍCH',materials='THƯ VIỆN')[key]))
            b=self.button(col,title,lambda k=key:self.show_tool(k))
            b.setCheckable(True)
            self.nav[key]=b
        col.addStretch()
        sidebar=QScrollArea()
        sidebar.setWidgetResizable(True)
        sidebar.setWidget(side)
        sidebar.setFixedWidth(max(166,side.sizeHint().width()+22))
        body.addWidget(sidebar)
        content=QVBoxLayout()
        body.addLayout(content,1)
        self.transfers=QHBoxLayout()
        content.addLayout(self.transfers)
        self.stack=QStackedWidget()
        content.addWidget(self.stack,1)
        self.note=QLabel('Chọn một công cụ. Dùng nút chuyển dữ liệu phía trên từng trang để tiếp tục.')
        self.note.setTextFormat(Qt.PlainText)
        self.note.setWordWrap(True)
        self.note.setStyleSheet('color:#144c63;background:#e3f0f2;padding:5px')
        main.addWidget(self.note)
        self.clock=QTimer(self)
        self.clock.timeout.connect(self.sync)
        self.sync()
        self.show_tool('ladder')

    def showEvent(self,event):
        super().showEvent(event)
        self.clock.start(1000)

    def hideEvent(self,event):
        self.clock.stop()
        super().hideEvent(event)

    def sync(self):
        connected=self.host.is_connected()
        self.connect_btn.setEnabled(not connected)
        self.connection.setText('CST đã kết nối' if connected else 'CST chưa kết nối')
        self.connection.setToolTip(str(self.host.controller.project_path or self.root))

    def connect_host(self):
        self.host.connect_cst()
        self.sync()

    def button(self,row,text,fn):
        b=QPushButton(text)
        b.setAutoDefault(False)
        b.clicked.connect(lambda _=False:self.call(fn))
        row.addWidget(b)
        return b

    def call(self,fn):
        try:
            fn()
        except Exception as exc:
            self.note.setText(str(exc))
            QMessageBox.warning(self,'RF Workbench',str(exc))
        finally:
            for key,b in self.nav.items():
                b.setChecked(key==self.current)

    def page(self,key):
        if key in self.pages:
            return self.pages[key]
        _,module,name=TOOLS[key]
        base=getattr(import_module('gui.'+module),name)
        work=self
        class Panel(base):
            def reject(self):
                work.reject()
            def close(self):
                work.reject()
                return True
        if key=='array':
            from antennas.arrays.station import KEY
            Panel.open_feed=lambda _:work.call(work.to_feed)
            args=(self.host,KEY)
        else:
            args=(self.host,)
        if key in ('dual','mimo'):
            def analysis(page):
                from antennas.library import CROSS
                n=2 if key=='dual' else page.count.value()*(2 if page.kind.currentData()==CROSS else 1)
                work.show_tool('metrics')
                dest=work.pages['metrics']
                dest.expected=n
                if key=='mimo':
                    dest.z.setValue(page.fields['ohms'].value())
                work.note.setText(f'Thiết kế có {n} cổng. Chọn đúng kết quả rồi nhấn → MIMO hoặc đọc file.')
            setattr(Panel,'mimo' if key=='dual' else 'analysis',analysis)
        panel=Panel(*args)
        view=PanelView()
        view.setWidgetResizable(False)
        view.setFrameShape(QFrame.NoFrame)
        panel.setParent(view,Qt.Widget)
        panel.setMinimumWidth(max(980,panel.minimumSizeHint().width()))
        panel.setMinimumHeight(max(590,panel.minimumSizeHint().height()))
        view.setWidget(panel)
        self.stack.addWidget(view)
        for button in panel.findChildren(QPushButton):
            if button.text()=='Đóng':
                button.setText('Về UAD')
        self.pages[key]=panel
        panel.rf_view=view
        return panel

    def show_tool(self,key):
        panel=self.page(key)
        if self.current=='materials' and key!='materials':
            from gui.rf_materials import update_lists
            for other in self.pages.values():
                update_lists(other)
        self.current=key
        self.stack.setCurrentWidget(panel.rf_view)
        self.heading.setText('RF WORKBENCH    /    '+TOOLS[key][0])
        for k,b in self.nav.items():
            b.setChecked(k==key)
        while self.transfers.count():
            item=self.transfers.takeAt(0)
            if item.widget():
                item.widget().hide()
                item.widget().deleteLater()
        def add(text,fn):
            self.button(self.transfers,text,fn)
        if key in ('ladder','filter','divider','coupler','metrics','multi'):
            add('Ghi kết quả vào phiên',self.capture)
        if key in ('ladder','filter','divider','coupler'):
            add('Phân tích ngay →',lambda:self.capture('multi'))
        if key in ('filter','match'):
            add('Chuyển sang mô phỏng mạch',self.to_circuit)
        if key in ('divider','ladder','coupler'):
            add('Dùng dữ liệu đã chọn',self.compare)
        if key=='divider':
            add('Ghi file đối chiếu',lambda:self.add_net(panel.measured))
        if key=='array':
            add('Đưa mảng sang mạng cấp',self.to_feed)
        if key=='feed':
            add('Xem mảng trong trình thiết kế',self.to_array)
        if key=='multi':
            add('Tách cặp vào phiên',self.extract)
            add('Phối hợp cổng vào',self.to_matching)
            add('Mạng đang xem → MIMO',lambda:self.capture('metrics'))
        self.transfers.addStretch()
        self.note.setText({
            'coupler':'Đọc kết quả CST / Touchstone hoặc chọn một mạng trong phiên để phân tích.',
            'multi':'Chọn cổng và áp dụng dải tần, Z trước khi chuyển kết quả. Tải tùy chỉnh chỉ áp dụng khi tách cặp.',
            'materials':'Danh sách vật liệu RF cập nhật khi rời trang. Chọn lại vật liệu để áp dụng thông số vừa sửa.',
            'ladder':'Phân tích ngay dùng kết quả tính của mạch. Đường nét đứt là dữ liệu đối chiếu.',
            'divider':'Phân tích ngay dùng đáp ứng lý tưởng của Wilkinson. File đối chiếu được ghi riêng.',
        }.get(key,'Chuyển mục ở cột trái để giữ nguyên cấu hình. Về UAD vẫn giữ phiên đến khi đóng ứng dụng.'))
        return panel

    def add_net(self,net):
        if net is None:
            raise ValueError('Chưa có kết quả. Hãy mở file hoặc tính lại.')
        self.sequence+=1
        self.networks.append(net)
        title=f'{self.sequence}  •  {net.n} cổng  •  {net.z:g} Ω  •  {net.f[0]:g}–{net.f[-1]:g} GHz  •  {Path(net.source).name}'
        self.listing.addItem(title)
        self.listing.setCurrentIndex(len(self.networks)-1)
        self.listing.setItemData(self.listing.currentIndex(),str(net.source),Qt.ToolTipRole)
        self.note.setText('Đã ghi vào phiên • '+title)
        return net

    def chosen(self):
        i=self.listing.currentIndex()
        if i<0:
            raise ValueError('Chọn kết quả trong phiên hoặc mở Touchstone.')
        return self.networks[i]

    def remove(self):
        i=self.listing.currentIndex()
        if i>=0:
            self.networks.pop(i)
            self.listing.removeItem(i)
            self.note.setText('Đã bỏ mục khỏi danh sách. File gốc vẫn giữ nguyên.')

    def open_file(self):
        paths,_=QFileDialog.getOpenFileNames(self,'Mở dữ liệu RF',str(self.root),
            'Dữ liệu RF (*.s*p *.S*P *.ts *.TS results.json)')
        pending=[]
        for path in paths:
            path=Path(path)
            if path.name=='results.json':
                records=json.loads(path.read_text(encoding='utf8'))
                for record in records:
                    name=record['file']
                    if not re.fullmatch(r'network_[0-9]+[.]s[0-9]+p',name):
                        raise ValueError('Tên file mạng trong bộ dữ liệu không hợp lệ.')
                    source=(path.parent/name).resolve()
                    if source.parent!=path.parent.resolve():
                        raise ValueError('File không thuộc bộ kết quả.')
                    net=touchstone(source)
                    if net.n!=record['ports'] or len(net.f)!=record['points'] or not np.isclose(net.z,record['ohm']):
                        raise ValueError('File Touchstone không khớp danh sách kết quả.')
                    net.source=str(record['source'])
                    pending.append(net)
            else:
                pending.append(touchstone(path))
        if pending:
            for net in pending:
                self.add_net(net)
            self.route('multi')

    def open_cst(self):
        page=self.show_tool('multi')
        original=page.original
        page.open_file(True)
        if page.original is not original:
            self.add_net(page.net)
        else:
            self.note.setText('Có thể chỉnh đơn vị, Run ID và Z gốc của CST tại trang này trước khi đọc.')

    def route(self,key):
        net=self.chosen()
        page=self.show_tool(key)
        if key=='multi':
            page.load(net)
        else:
            page.load_network(net)
        self.note.setText(f'Đang phân tích • {self.listing.currentText()}'+
            (' • Chỉ diễn giải chỉ số MIMO khi ma trận thuộc hệ anten phù hợp.' if key=='metrics' else ''))

    def save_set(self):
        self.chosen()
        folder=QFileDialog.getExistingDirectory(self,'Lưu các ma trận S trong phiên',str(self.root))
        if not folder:
            return
        root=Path(folder)/datetime.now().strftime('RF_%Y%m%d_%H%M%S_%f')
        root.mkdir()
        records=[]
        for i,net in enumerate(self.networks,1):
            name=f'network_{i:03d}.s{net.n}p'
            write_snp(net,root/name)
            records.append(dict(file=name,source=net.source,ports=net.n,points=len(net.f),ohm=net.z))
        (root/'results.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf8')
        self.note.setText('Đã lưu ma trận S • '+str(root))

    def valid(self,key):
        page=self.pages[key]
        if key=='multi':
            if not page.ready or page.applied!=(page.lo.value(),page.hi.value(),page.z.value()):
                raise ValueError('Kiểm tra dải tần và nhấn Áp dụng dải và Z.')
        elif key=='ladder':
            if not page.actions[-1].isEnabled():
                raise ValueError('Kiểm tra giá trị linh kiện.')
        elif not page.save.isEnabled():
            raise ValueError('Cần áp dụng thông số và tính lại trước khi chuyển.')
        return page

    def capture(self,destination=None):
        key=self.current
        p=self.valid(key)
        if key=='filter':
            net=filter_network(p)
        elif key=='divider':
            f,s=p.active.response()
            net=Network(f,s,'Wilkinson lý tưởng',p.active.z)
        elif key=='coupler':
            net=p.measured
        else:
            net=p.net
        self.add_net(net)
        if destination:
            self.route(destination)

    def extract(self):
        p=self.valid('multi')
        data=pair(p.net,p.j,p.i,p.termination)
        data.source=f'{p.net.source} • {data.source}'
        self.add_net(data)

    def compare(self):
        n=self.chosen()
        p=self.valid(self.current)
        if self.current=='coupler':
            p.inspect_network(n)
        else:
            count=2 if self.current=='ladder' else 3
            if n.n!=count or not np.isclose(n.z,p.active.z):
                raise ValueError(f'Cần {count} cổng và Z = {p.active.z:g} Ω. Có thể đổi Z trong Mạng nhiều cổng.')
            if count==2:
                p.plot(n)
            else:
                p.measured=n
                p.refresh()
            p.tabs.setCurrentIndex(count-2)
        self.note.setText('Đối chiếu • '+self.listing.currentText())

    def replace_ok(self,key):
        return key not in self.pages or QMessageBox.question(self,'RF Workbench',
            'Thay cấu hình đang mở trong '+TOOLS[key][0]+' bằng dữ liệu chuyển sang?',
            QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes

    def to_circuit(self):
        d=to_ladder(self.valid(self.current),self.current)
        if self.replace_ok('ladder'):
            self.show_tool('ladder').restore(d)
            self.note.setText('Đã chuyển linh kiện lý tưởng. Hai đầu dùng cùng Z tham chiếu, không kèm tải anten. Kiểm tra lại PCB trước khi dựng.')

    def to_matching(self):
        from simulation.matching import validate
        p=self.valid('multi')
        net=p.net
        r=net.s[:,p.j,p.j]
        if np.any(abs(1-r)<1e-12):
            raise ValueError('Có điểm phản xạ hở mạch. Thu hẹp dải tần.')
        z=net.z*(1+r)/(1-r)
        data=validate(np.column_stack((net.f,z.real,z.imag)))
        if not 1e-6<=net.z<=1e6 or not 1e-6<=net.f[p.k]<=10000:
            raise ValueError('Tần số hoặc Z nằm ngoài phạm vi phối hợp.')
        if self.replace_ok('match'):
            page=self.show_tool('match')
            page.fields['f0'].setDecimals(10)
            page.source_mode(data)
            page.fields['ref'].setValue(net.z)
            page.fields['f0'].setValue(net.f[p.k])
            page.calculate()
            self.note.setText(f'Tải từ P{p.j+1} • các cổng còn lại phối hợp theo {net.z:g} Ω.')

    def to_feed(self):
        from antennas.arrays.feed import Feed
        from antennas.arrays.station import KEY
        p=self.valid('array')
        a=p.arr
        if a is None or p.e.key!=KEY or len(a.xyz)!=8 or a.settings['layout']!='Linear':
            raise ValueError('Cần mảng trạm gốc 1×8 tuyến tính.')
        if self.replace_ok('feed'):
            self.show_tool('feed').restore(a,p.e,Feed(f=a.settings['frequency'],z=a.settings['ohms']))
            self.note.setText('Đã chuyển hình học 1×8. Mạng cấp dùng trọng số đều, không áp dụng pha quét.')

    def to_array(self):
        a,e,_=self.valid('feed').active
        if self.replace_ok('array'):
            self.show_tool('array').restore(a,e)
