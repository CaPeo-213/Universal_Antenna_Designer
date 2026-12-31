"""Unified desktop workspace and Ribbon."""
from core.vi import vi as _vi

import json
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QEventLoop, Qt, QTimer, QUrl
from PySide6.QtGui import QAction, QDesktopServices, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDockWidget,
    QFileDialog,
    QFileSystemModel,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QTabBar,
    QTabWidget,
    QToolBar,
    QTreeView,
    QVBoxLayout,
    QWidget,
)

from core.config import VERSION
from farfield.viewer import Viewer as Gain
from gui.antenna_library import AntennaLibrary
from gui.main_window import MainWindow
from radiation.viewer import PatternViewer
from reports.dialog import ReportDialog
from reports.report import DEMO, design_rows, fmt
from research.dashboard import DEMO as PAPER_SAMPLE
from research.dashboard import ResearchHome
from research.history import History
from results.viewer import Viewer as Sweep
from simulation.workflow import Setup

NAMES = {
    "research": "Research Dashboard",
    "papers": "Paper Library",
    "extract": "PDF Extraction",
    "pdf": "PDF Reader",
    "library": "Antenna Library",
    "s11": "Result Viewer",
    "gain": "Gain & Efficiency",
    "pattern": "Radiation Pattern",
    "report": "Automatic Report",
    "json": "Design JSON",
}
KINDS = {
    ".pdf": "pdf",
    ".csv": "s11",
    ".cst": "s11",
    ".ffs": "pattern",
    ".json": "json",
}


class Page(QScrollArea):
    def __init__(self, widget):
        super().__init__()
        widget.setParent(self, Qt.Widget)
        self.setWidgetResizable(True)
        self.setWidget(widget)
        self.setFrameShape(QScrollArea.NoFrame)


class Dashboard(MainWindow):
    def __init__(
        self, connection, controller, vba_engine, project_dir, *, watch_files=True
    ):
        super().__init__(connection, controller, vba_engine, project_dir)
        self.root = self.project_dir.resolve()
        from gui.compute import load_preferences
        load_preferences(self.root)
        self.history = History(self.root)
        self.watch_files = watch_files
        self.tree_root = self.root
        self.busy = False
        self.reports_menu = self.menuBar().addMenu(_vi("Reports"))
        self.reports_menu.addAction(
            _vi("Automatic Report…"), lambda: self.open_tab("report")
        )
        self.reports_menu.addAction(_vi("Report from tab"), self.report_current)
        self.setWindowTitle(_vi(f"Universal Antenna Designer   •   v{VERSION}"))
        self.resize(1440, 900)
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.setCentralWidget(self.tabs)
        self.home = self.start_page()
        self.tabs.addTab(self.home, _vi("Overview"))
        for side in (QTabBar.LeftSide, QTabBar.RightSide):
            self.tabs.tabBar().setTabButton(0, side, None)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.state = QLabel()
        self.progress = QProgressBar()
        self.progress.setMaximumWidth(135)
        self.progress.setTextVisible(False)
        self.statusBar().addPermanentWidget(self.state)
        self.compute_state = QLabel()
        self.statusBar().addPermanentWidget(self.compute_state)
        self.statusBar().addPermanentWidget(self.progress)
        self.progress.hide()
        self.create_docks()
        self.ribbon()
        tools_menu = self.menuBar().addMenu("Tính toán / GPU")
        tools_menu.addAction("Simulation Control Center…", self.control_center)
        tools_menu.addAction("Cấu hình GPU toàn hệ thống…", self.compute_settings)
        tools_menu.addAction("Giám sát tài nguyên / Hàng đợi CST…", self.resource_monitor)
        tools_menu.addAction("Chạy GPU dự án CST đang mở…", self.gpu_existing)
        self.tabs.currentChanged.connect(self.inspect)
        self.tabs.currentChanged.connect(self.refresh_research)
        self.clock = QTimer(self)
        self.clock.timeout.connect(self.sync)
        self.clock.start(500)
        self.sync()
        self.inspect()
        self.note(f"Ready • UAD {VERSION}")
        self.default_state = self.saveState()

    def start_page(self):
        page = QWidget()
        from research.workspace_ribbon import icon

        self.setWindowIcon(icon("3D"))
        page.setObjectName("overview")
        page.setStyleSheet("""
        QWidget#overview {background:#f0f4f9;}
        QWidget#overview QLabel {color:#193956;}
        QWidget#overview QPushButton {color:#163957;border:1px solid #b8c9db;
          border-radius:3px;background:white;text-align:left;padding:9px;font-size:14px;}
        QWidget#overview QPushButton:hover {background:#deefff;border-color:#297aca;}
        """)
        v = QVBoxLayout(page)
        v.setContentsMargins(32, 28, 32, 28)
        v.setSpacing(9)
        v.addStretch()
        v.addWidget(
            QLabel(
                _vi(f"<b>UAD &nbsp; / &nbsp; {VERSION} &nbsp; &nbsp; • &nbsp; &nbsp; CST STUDIO SUITE 2024</b>")
            )
        )
        v.addWidget(QLabel(_vi('<span style="font-size:25px">Antenna workspace</span>')))
        self.active = QLabel()
        self.active.setTextFormat(Qt.PlainText)
        self.active.setWordWrap(True)
        v.addWidget(self.active)
        quick = QHBoxLayout()
        for name, label, action in [
            ("rect", "New CAD sketch…", self.new_cad_sketch),
            ("3D", "Open CAD demo", self.cad_demo),
        ]:
            btn = QPushButton(icon(name), _vi(label))
            btn.clicked.connect(action)
            quick.addWidget(btn)
        v.addLayout(quick)
        grid = QGridLayout()
        items = [
            ("01    Antenna Library", self.show_library),
            ("02    Simulation Setup", self.simulate),
            ("03    S11  /  VSWR", lambda: self.open_tab("s11")),
            ("04    Gain  /  Efficiency", lambda: self.open_tab("gain")),
            ("05    Radiation Pattern", lambda: self.open_tab("pattern")),
            ("06    Automatic Report", lambda: self.open_tab("report")),
        ]
        for i, (label, fn) in enumerate(items):
            b = QPushButton(_vi(label))
            b.clicked.connect(fn)
            grid.addWidget(b, i // 2, i % 2)
        v.addLayout(grid)
        demo = QPushButton(_vi("Open demo   •   S11 + Gain + Pattern + Report"))
        demo.clicked.connect(self.demo)
        v.addWidget(demo)
        helptext = QLabel(
            _vi("Double-click a file in Project Tree to inspect it. Open CST projects for editing via CST → Open Project.")
        )
        helptext.setWordWrap(True)
        v.addWidget(helptext)
        v.addStretch()
        return page

    def create_docks(self):
        menu = self.menuBar().addMenu(_vi("View"))
        self.docks = []

        def dock(name, widget, area):
            d = QDockWidget(_vi(name), self)
            d.setObjectName(name)
            d.setWidget(widget)
            self.addDockWidget(area, d)
            menu.addAction(_vi(d.toggleViewAction()))
            self.docks.append(d)

        self.model = QFileSystemModel(self)
        if not self.watch_files:
            self.model.setOption(QFileSystemModel.Option.DontWatchForChanges, True)
        self.model.setNameFilters(
            ["*.json", "*.csv", "*.cst", "*.ffs", "*.pdf", "*.docx", "*.xlsx"]
        )
        self.model.setNameFilterDisables(False)
        self.tree = QTreeView()
        self.tree.setModel(self.model)
        self.tree.setRootIndex(self.model.setRootPath(str(self.root)))
        for i in range(1, 4):
            self.tree.hideColumn(i)
        self.tree.setHeaderHidden(True)
        self.tree.setMinimumWidth(155)
        self.tree.doubleClicked.connect(self.tree_open)
        self.tree.clicked.connect(
            lambda idx: self.file_info(Path(self.model.filePath(idx)))
        )
        dock("Project Tree", self.tree, Qt.LeftDockWidgetArea)
        self.props = QPlainTextEdit()
        self.props.setReadOnly(True)
        self.props.setMinimumWidth(155)
        dock("Properties", self.props, Qt.RightDockWidgetArea)
        self.console_out = QPlainTextEdit()
        self.console_out.setReadOnly(True)
        self.console_out.setMaximumHeight(145)
        self.console_out.setStyleSheet(
            "background:#0c1e2d;color:#bee4e7;font:12px Consolas;"
        )
        self.console_out.textChanged.connect(self.scroll_log)
        dock("Console", self.console_out, Qt.BottomDockWidgetArea)
        self.resizeDocks(self.docks[:2], [215, 215], Qt.Horizontal)
        menu.addAction(_vi("Reset layout"), lambda: self.restoreState(self.default_state))

    def scroll_log(self):
        sb = self.console_out.verticalScrollBar()
        sb.setValue(sb.maximum())

    def note(self, text):
        self.console_out.appendPlainText(_vi(datetime.now().strftime("%H:%M:%S  ") + text))
        self.statusBar().showMessage(_vi(text), 4500)

    def ribbon(self):
        handlers = self.commands()
        bar = QToolBar(_vi("Ribbon"), self)
        bar.setObjectName("Ribbon")
        bar.setMovable(False)
        self.addToolBar(bar)
        self.groups = QTabWidget()
        self.groups.setFixedHeight(84)
        self.groups.setStyleSheet(
            "QTabWidget::pane{border:1px solid #c6d5e6;background:white} QTabBar::tab{padding:6px 16px;background:#e9eff6;color:#183956} QTabBar::tab:selected{background:#1964a6;color:white} QPushButton{padding:6px 9px;background:white;color:#163957;border:1px solid #c8d6e6} QPushButton:hover{background:#dfedfc}"
        )
        bar.addWidget(self.groups)

        def group(title, commands):
            box = QWidget()
            row = QHBoxLayout(box)
            row.setContentsMargins(6, 4, 4, 4)
            for label, slot in commands:
                btn = QPushButton(_vi(label.replace("&", "&&")))
                if title == "Design" and label == "Antenna Library":
                    btn.setToolTip(
                        _vi("Browse antenna templates and open a designer (Ctrl+L)")
                    )
                    btn.setStyleSheet(
                        "QPushButton {background:#155e80;color:white;border:1px solid #114e6b;border-radius:4px;padding:6px 14px;font-weight:bold;} QPushButton:hover {background:#20769c;} QPushButton:pressed {background:#103f57;}"
                    )
                if isinstance(slot, str):
                    setattr(self, slot, btn)
                    btn.clicked.connect(
                        lambda checked=False, fn=handlers[slot]: self.invoke(fn)
                    )
                else:
                    btn.clicked.connect(slot)
                row.addWidget(btn)
            row.addStretch()
            self.groups.addTab(box, _vi(title))

        group(
            "Home",
            [
                ("Overview", lambda: self.tabs.setCurrentWidget(self.home)),
                ("Open data…", self.choose),
                ("Browse folder…", self.browse),
                ("Project folder", self.folder),
                ("Demo", self.demo),
            ],
        )
        group(
            "CST",
            [
                ("Detect API", "btn_detect"),
                ("Connect CST", "btn_connect"),
                ("New Project", "btn_new"),
                ("Open Project", "btn_open"),
                ("Save Project", "btn_save"),
                ("Cấu hình GPU…", self.compute_settings),
                ("Tài nguyên / Hàng đợi…", self.resource_monitor),
                ("Chạy GPU dự án…", self.gpu_existing),
            ],
        )
        group(
            "VBA",
            [
                ("Test VBA", "btn_vba"),
                ("Configure Units", "btn_units"),
                ("Create Demo Brick", "btn_brick"),
                ("Quick Rectangular Test", "btn_patch"),
            ],
        )
        group(
            "Design",
            [
                ("Antenna Library", self.show_library),
                ("Matching Network…", lambda *_: self.open_matching()),
                ("Sweep JSON…", self.sweep_json),
                ("RF Filters…", self.open_filters),
                ("Auto Design…", self.auto_design),
                ("New CAD sketch…", self.new_cad_sketch),
                ("Material Manager", "btn_material"),
                ("Simulation Setup", self.simulate),
            ],
        )
        group("RF Workbench", [
            ("Mở Workbench",self.open_rf_workbench),
            ("Mạch RF",lambda:self.rf_page("ladder")),
            ("Bộ lọc",lambda:self.rf_page("filter")),
            ("Wilkinson",lambda:self.rf_page("divider")),
            ("Coupler / Balun",lambda:self.rf_page("coupler")),
            ("Mảng ±45°",lambda:self.rf_page("array")),
            ("Mạng cấp",lambda:self.rf_page("feed")),
            ("MIMO",lambda:self.rf_page("mimo")),
            ("Phân tích mạng",lambda:self.rf_page("multi")),
            ("Mô phỏng CST",self.control_center)])
        group("Mô phỏng",[
            ("Simulation Control Center",self.control_center),
            ("Advanced Mesh Designer",self.mesh_designer),
            ("Port && Boundary",self.port_designer),
            ("Parametric Study Pro",self.study_pro),
            ("Thiết lập anten",self.simulate),
            ("Tài nguyên",lambda:self.center_page(1)),
            ("Hàng đợi",lambda:self.center_page(3)),
            ("Ước lượng mesh",lambda:self.center_page(4)),
            ("Lịch sử",lambda:self.center_page(5))])
        group(
            "Results",
            [
                (NAMES[k], lambda checked=False, key=k: self.open_tab(key))
                for k in ("s11", "gain", "pattern", "report")
            ]
            + [("Field && Radiation Analyzer", self.field_analyzer),("Report from tab", self.report_current)],
        )
        group(
            "Research",
            [
                ("Research Dashboard", self.show_research),
                ("Paper Library", self.show_papers),
                ("Add current PDF", self.add_paper),
                ("Open PDF…", self.choose_pdf),
                ("Extract PDF", self.extract_pdf),
                ("Batch PDF…", self.batch_pdf),
                ("Open reconstruction…", self.open_reconstruction),
                ("Sample paper", lambda: self.open_file(PAPER_SAMPLE)),
            ],
        )
        for label, shortcut, fn in [
            ("Open PDF", "Ctrl+Shift+O", self.choose_pdf),
            ("Paper Library", "Ctrl+Shift+L", self.show_papers),
            ("Library", "Ctrl+L", self.show_library),
            ("Open", "Ctrl+O", self.choose),
            ("Close tab", "Ctrl+W", self.close_current),
            ("Report", "Ctrl+R", lambda: self.open_tab("report")),
        ]:
            action = QAction(_vi(label), self)
            action.setShortcut(QKeySequence(shortcut))
            action.triggered.connect(fn)
            self.addAction(_vi(action))

    def invoke(self, command):
        try:
            command()
        finally:
            self.sync()

    def sync(self):
        self.update_controls()
        from gui.compute import last_text
        self.compute_state.setText(last_text())
        current = getattr(self.controller, "project_path", None)
        self.active.setText(
            _vi("CST project   /   " + str(current or "No saved project selected"))
        )
        page = self.tabs.currentWidget()
        if page not in (self.home, None):
            self.rename_page(page)
        if not self.tree.hasFocus() and not self.props.hasFocus():
            if page is not None and getattr(page, "kind", "") != "json":
                self.inspect()

    def sources(self, page):
        w = page.widget()
        if page.kind == "gain":
            return w.files if w.results else []
        if page.kind == "pattern":
            return list(dict.fromkeys(path for _, path in w.data))
        if page.kind == "s11":
            return [w.path] if w.pts else []
        if page.kind in ("json", "pdf", "extract"):
            return [page.path]
        return []

    def rename_page(self, page):
        files = self.sources(page)
        key = page.kind
        prefix = {
            "pdf": "PDF",
            "extract": "Extract",
            "s11": "S11",
            "gain": "Gain",
            "pattern": "Pattern",
            "json": "JSON",
        }
        title = NAMES[key]
        if files:
            title = prefix[key] + " • " + files[0].name
            if len(files) > 1:
                title += f" +{len(files) - 1}"
        i = self.tabs.indexOf(page)
        if self.tabs.tabText(i) != _vi(title):
            self.tabs.setTabText(i, _vi(title))
        self.tabs.setTabToolTip(i, _vi(chr(10).join(map(str, files)) or title))

    def report_current(self):
        page = self.tabs.currentWidget()
        if page is self.home or page.kind in (
            "report",
            "library",
            "pdf",
            "extract",
            "research",
        ):
            self.open_tab("report")
            return
        files = self.sources(page)
        if files:
            dialog = self.open_tab("report")
            if dialog is not None:
                dialog.inputs[
                    {"s11": 3, "json": 2, "gain": 4, "pattern": 4}[page.kind]
                ].setText("|".join(map(str, files)))
                if page.kind == "s11":
                    dialog.unit.setCurrentText(page.widget().unit.currentText())
        else:
            self.note("Load data first")

    def browse(self):
        folder = QFileDialog.getExistingDirectory(
            self, _vi("Project Tree"), str(self.tree_root)
        )
        if folder:
            self.tree_root = Path(folder)
            self.tree.setRootIndex(self.model.setRootPath(folder))
            self.tree.setToolTip(_vi(folder))
            self.note("Browsing " + folder)

    def folder(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.root)))

    def auto_design(self):
        from gui.auto_design import AutoDesignDialog

        dialog = AutoDesignDialog(self)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()
            self.update_controls()
            self.sync()

    def study_pro(self):
        from gui.study import Study
        d=Study(self)
        try:
            d.exec()
        finally:
            d.deleteLater()
            self.sync()

    def field_analyzer(self):
        from gui.field_analyzer import Analyzer
        dialog=Analyzer(self)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()

    def port_designer(self):
        from gui.port_designer import Designer
        d=Designer(self)
        try:
            d.exec()
        finally:
            d.deleteLater()
            self.sync()

    def mesh_designer(self):
        from gui.mesh_designer import Designer
        d=Designer(self)
        try:
            d.exec()
        finally:
            d.deleteLater()
            self.sync()

    def control_center(self):
        self.center_page(0)

    def center_page(self,index):
        from gui.control_center import ControlCenter
        try:
            d=ControlCenter(self)
        except Exception as exc:
            QMessageBox.warning(self,"Simulation Control Center",str(exc))
            return
        try:
            d.tabs.setCurrentIndex(index)
            d.exec()
        finally:
            d.shutdown()
            d.deleteLater()
            self.sync()

    def open_rf_workbench(self):
        self.rf_page(None)

    def rf_page(self,key):
        from gui.workbench import Workbench
        if getattr(self, "rf_workspace", None) is None:
            self.rf_workspace = Workbench(self)
        if key:
            self.rf_workspace.call(lambda:self.rf_workspace.show_tool(key))
        self.rf_workspace.sync()
        self.rf_workspace.exec()
        self.sync()

    def multiport_analyzer(self):
        from gui.multiport import Analyzer
        dialog=Analyzer(self)
        dialog.exec()
        dialog.deleteLater()

    def rf_circuit(self):
        from gui.rf_circuit import Designer
        dialog=Designer(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def coupler_designer(self):
        from gui.coupler import Designer
        dialog=Designer(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def divider_designer(self):
        from gui.divider import Designer
        dialog=Designer(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def corporate_feed(self):
        from gui.feed import Designer
        dialog=Designer(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def station_array(self):
        from gui.array_pro import ArrayPro
        from antennas.arrays.station import KEY
        dialog=ArrayPro(self,KEY)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def dual_designer(self):
        from gui.dual import Designer
        dialog=Designer(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def mimo_analyzer(self):
        from gui.mimo_analysis import Analyzer
        dialog=Analyzer(self)
        dialog.exec()
        dialog.deleteLater()

    def mimo_designer(self):
        from gui.mimo import MimoDialog
        dialog = MimoDialog(self)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()
            self.sync()

    def resource_monitor(self):
        from gui.resources import ResourceDialog
        try:
            dialog = ResourceDialog(self)
        except Exception as exc:
            QMessageBox.warning(self, "Tài nguyên / Hàng đợi", str(exc))
            return
        try:
            dialog.exec()
        finally:
            dialog.shutdown()
            dialog.deleteLater()
            self.sync()

    def compute_settings(self):
        from gui.compute import ComputeDialog
        dialog = ComputeDialog(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def gpu_existing(self):
        from gui.compute import ExistingGPUDialog
        if not self.require_project():
            return
        dialog = ExistingGPUDialog(self)
        dialog.exec()
        dialog.deleteLater()
        self.sync()

    def simulate(self):
        dialog = Setup(self)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()
            self.update_controls()
            self.sync()

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            _vi("Open data"),
            str(self.tree_root),
            _vi("UAD (*.csv *.cst *.json *.ffs *.pdf)"),
        )
        if path:
            self.open_file(Path(path))

    def tree_open(self, index):
        path = Path(self.model.filePath(index))
        if path.is_file():
            self.open_file(path)

    def refresh_research(self, *_):
        page = self.tabs.currentWidget()
        if getattr(page, "kind", None) == "research":
            page.widget().refresh()
            self.inspect()

    def show_papers(self):
        return self.open_tab("papers")

    def add_paper(self):
        page = self.tabs.currentWidget()
        if getattr(page, "kind", None) != "pdf":
            self.statusBar().showMessage(
                _vi("Open a PDF first or use Paper Library → Import PDFs."), 6000
            )
            return
        library = self.show_papers()
        if library is not None:
            library.begin([page.path])

    def show_research(self):
        return self.open_tab("research")

    def batch_pdf(self):
        from research.batch_view import BatchDialog
        from tempfile import mkdtemp

        files, _ = QFileDialog.getOpenFileNames(
            self, _vi("Chọn nhiều bài báo"), str(self.root), _vi("PDF (*.pdf *.PDF)")
        )
        if not files:
            return
        parent = QFileDialog.getExistingDirectory(
            self, _vi("Lưu kết quả vào thư mục con mới")
        )
        if not parent:
            return
        try:
            folder = Path(mkdtemp(prefix="UAD_Batch_", dir=parent))
            dialog = BatchDialog(self, files, folder)
            self.log("Batch PDF • " + str(folder))
            dialog.exec()
            dialog.deleteLater()
        except OSError as exc:
            QMessageBox.warning(self, _vi("Batch PDF"), _vi(str(exc)))

    def extract_pdf(self):
        page = self.tabs.currentWidget()
        kind = getattr(page, "kind", None)
        if kind == "papers":
            return page.widget().extract()
        if kind in ("pdf", "extract"):
            return self.open_tab("extract", page.path)
        file, _ = QFileDialog.getOpenFileName(
            self, _vi("Extract PDF"), str(self.root), _vi("PDF (*.pdf *.PDF)")
        )
        if file:
            return self.open_tab("extract", Path(file))

    def cad_demo(self):
        from research.reconstruction_view import reopen

        reopen(
            self,
            Path(__file__).resolve().parents[1]
            / "assets/demo/workspace089/design.json",
        )

    def new_cad_sketch(self):
        from research.new_sketch import launch

        launch(self)

    def open_reconstruction(self):
        from research.reconstruction_view import reopen

        name, _ = QFileDialog.getOpenFileName(
            self, _vi("Open reconstructed model"), str(self.root), _vi("Design JSON (*.json)")
        )
        if name:
            reopen(self, Path(name))

    def choose_pdf(self):
        name, _ = QFileDialog.getOpenFileName(
            self,
            _vi("Open research paper"),
            str(self.tree_root),
            _vi("PDF documents (*.pdf *.PDF)"),
        )
        if name:
            return self.open_file(Path(name))

    def open_file(self, path):
        ext = path.suffix.lower()
        if ext in KINDS:
            return self.open_tab(KINDS[ext], path)
        elif ext in (".docx", ".xlsx"):
            if not QDesktopServices.openUrl(QUrl.fromLocalFile(str(path))):
                self.note("Cannot open " + path.name)

    def file_info(self, path):
        text = [path.name, "", str(path)]
        try:
            if path.is_file():
                text.extend(
                    [
                        "",
                        f"{path.stat().st_size:,} bytes",
                        datetime.fromtimestamp(path.stat().st_mtime).strftime(
                            "%d/%m/%Y  %H:%M"
                        ),
                    ]
                )
            if path.suffix.lower() == ".json" and path.is_file():
                obj = json.loads(path.read_text(encoding="utf-8-sig"))
                text.extend(
                    [""] + [f"{k}\n{fmt(v)} {u}" for k, v, u in design_rows(obj)]
                )
        except Exception as exc:
            text.append(str(exc))
        self.props.setPlainText(_vi("\n".join(text)))

    def inspect(self, *_):
        page = self.tabs.currentWidget()
        if page is None:
            return
        if page is self.home:
            text = "KHÔNG GIAN LÀM VIỆC\n\n" + str(self.root) + "\n\n" + self.active.text()
        else:
            w = page.widget()

            if page.kind == "json":
                self.file_info(page.path)
                return
            text = _vi(NAMES[page.kind]) + "\n"
            if any(p.name.startswith("demo_") for p in self.sources(page)):
                text += "Ví dụ • Dữ liệu giả lập\n"
            for field in ("source", "summary", "status", "note"):
                label = getattr(w, field, None)
                if isinstance(label, QLabel):
                    text += "\n" + label.text() + "\n"
        if text != self.props.toPlainText():
            self.props.setPlainText(text)

    def sweep_json(self):
        from gui.sweep import choose
        choose(self)

    def open_filters(self):
        from gui.filters import FilterDialog
        d=FilterDialog(self)
        try:
            d.exec()
        finally:
            d.deleteLater()

    def open_matching(self, frequency=3.8):
        from gui.matching import MatchingDialog
        d=MatchingDialog(self,frequency)
        try:
            d.exec()
        finally:
            d.deleteLater()

    def show_library(self):
        for index in range(self.tabs.count()):
            page = self.tabs.widget(index)
            if getattr(page, "kind", None) == "library":
                self.tabs.setCurrentIndex(index)
                return page.widget()
        return self.open_tab("library")

    def open_tab(self, kind, path=None):
        if self.busy:
            return
        if kind in ("pdf", "extract"):
            path = Path(path).resolve()
        if kind in ("pdf", "research", "papers", "extract"):
            for i in range(self.tabs.count()):
                existing = self.tabs.widget(i)
                if getattr(existing, "kind", None) == kind and existing.path == path:
                    self.tabs.setCurrentIndex(i)
                    self.refresh_research()
                    return existing.widget()
        self.busy = True
        self.progress.setRange(0, 0)
        self.progress.show()
        self.statusBar().showMessage(_vi("Opening " + NAMES[kind]))
        QApplication.processEvents(QEventLoop.ExcludeUserInputEvents)
        try:
            project = getattr(self.controller, "project_path", None)
            if kind == "papers":
                from research.library import PaperLibrary

                widget = PaperLibrary(self)
            elif kind == "extract":
                from research.extraction_view import Extraction

                widget = Extraction(self, path)
            elif kind == "research":
                widget = ResearchHome(self)
            elif kind == "pdf":
                try:
                    from research.reader import Reader
                except ImportError as exc:
                    raise RuntimeError(
                        "Qt PDF unavailable. Run python -m pip install -r requirements.txt in .venv. "
                        + str(exc)
                    ) from exc
                widget = Reader(path, self.history)
            elif kind == "library":
                widget = AntennaLibrary(self)
            elif kind == "s11":
                widget = Sweep(self, None if path else project)
                if path:
                    widget.load(path)
            elif kind == "gain":
                widget = Gain(self, project)
                if path:
                    widget.load([path])
            elif kind == "pattern":
                widget = PatternViewer(self, project)
                if path:
                    widget.load([path])
            elif kind == "report":
                widget = ReportDialog(self, self.root)
                if path:
                    widget.demo()
            else:
                obj = json.loads(path.read_text(encoding="utf-8-sig"))
                widget = QPlainTextEdit()
                widget.setReadOnly(True)
                widget.setPlainText(json.dumps(obj, ensure_ascii=False, indent=2))
            page = Page(widget)
            page.path = path
            page.kind = kind
            if isinstance(widget, QDialog):
                widget.finished.connect(
                    lambda result, p=page: self.close_tab(self.tabs.indexOf(p))
                )
            title = path.name if path and kind != "report" else NAMES[kind]
            if kind == "gain":
                title = "Gain • " + title if path else title
            index = self.tabs.addTab(page, _vi(title))
            self.tabs.setCurrentIndex(index)
            self.rename_page(page)
            if kind == "pdf":
                widget.canvas.setFocus()
            self.inspect()
            self.note("Opened " + title)
            return widget
        except Exception as exc:
            self.note(str(exc))
            QMessageBox.warning(self, _vi("Open data"), _vi(str(exc)))
        finally:
            self.busy = False
            self.progress.hide()

    def demo(self):
        for kind, path in [
            ("s11", DEMO[1]),
            ("gain", DEMO[2]),
            ("pattern", DEMO[2]),
            ("report", DEMO[0]),
        ]:
            self.open_tab(kind, path)

    def close_current(self):
        self.close_tab(self.tabs.currentIndex())

    def close_tab(self, index):
        page = self.tabs.widget(index)
        if page is not None and page is not self.home:
            if page.kind == "papers":
                page.widget().timer.stop()
            if page.kind in ("pdf", "extract"):
                page.widget().release()
            self.tabs.removeTab(index)
            page.deleteLater()

    def closeEvent(self, event):
        if self.busy:
            event.ignore()
            return
        for i in range(self.tabs.count()):
            page = self.tabs.widget(i)
            if getattr(page, "kind", None) == "papers":
                page.widget().timer.stop()
            if getattr(page, "kind", None) in ("pdf", "extract"):
                page.widget().release()
        event.accept()
