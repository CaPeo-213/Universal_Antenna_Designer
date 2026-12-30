"""Browse templates offline. Geometry is submitted only through the designer."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from antennas.catalog import REGISTRY
from antennas import pro, library
from gui.pro_library import ProControls, show_pro
from gui.library_views import display, page
from antennas.arrays.element import element
from gui.antenna_preview import AntennaPreviewWidget


class AntennaLibrary(QWidget):
    def __init__(self, window, registry=REGISTRY):
        super().__init__()
        self.host = window
        self.registry = registry
        self.extra = library.EXTRA if registry is REGISTRY else {}
        self.pro_params = None
        self.current = None
        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        top.addWidget(QLabel(_vi("<b>Antenna Library Pro</b>")))
        self.search = QLineEdit()
        self.search.setClearButtonEnabled(True)
        self.search.setPlaceholderText(_vi("Search by name, ID or keyword…"))
        top.addWidget(self.search, 1)
        self.family = _VN_QComboBox()
        self.family.addItem("All families", None)
        for family in sorted(
            {s.family for s in registry.search()}
            | {s.family for s in self.extra.values()}
        ):
            self.family.addItem(family, family)
        top.addWidget(self.family)
        self.fractal_pro = QPushButton(_vi("Fractal Pro…"))
        self.fractal_pro.setStyleSheet(
            "background:#146581;color:white;padding:6px 12px;font-weight:bold"
        )
        self.fractal_pro.clicked.connect(self.open_fractal_pro)
        top.addWidget(self.fractal_pro)
        self.array_button = QPushButton(_vi("Array Pro…"))
        self.array_button.setStyleSheet(
            "background:#164e81;color:white;padding:6px 12px;font-weight:bold"
        )
        self.array_button.clicked.connect(self.open_array)
        top.addWidget(self.array_button)
        layout.addLayout(top)
        self.inputs = ProControls(self)
        from PySide6.QtWidgets import QStackedWidget

        self.header = QStackedWidget()
        self.header.addWidget(self.inputs)
        self.info = ProControls(self)
        self.info.setToolTip(_vi("Thông số tham khảo. Chỉnh trong Designer."))
        for box in (
            self.info.frequency,
            self.info.h,
            self.info.scale,
            self.info.material,
        ):
            box.blockSignals(True)
            box.setEnabled(False)
            box.setStyleSheet("color:#334e63;background:#edf3f6")
        self.info.refresh.setText(_vi("Chỉ đọc"))
        self.info.refresh.setEnabled(False)
        self.info.show()
        self.header.addWidget(self.info)
        self.header.setFixedHeight(max(32, self.inputs.sizeHint().height() + 4))
        self.inputs.show()
        layout.addWidget(self.header)
        split = QSplitter(Qt.Horizontal)
        left = QWidget()
        side = QVBoxLayout(left)
        side.setContentsMargins(0, 0, 6, 0)
        self.count = QLabel()
        side.addWidget(self.count)
        self.items = QListWidget()
        self.items.setWordWrap(True)
        self.items.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.items.setStyleSheet(
            "QListWidget::item {padding:10px;} QListWidget::item:selected {background:#175878;color:white;}"
        )
        side.addWidget(self.items, 1)
        self.summary = QLabel()
        self.status = QLabel()
        for label in (self.summary, self.status):
            label.setTextFormat(Qt.PlainText)
            label.setWordWrap(True)
            label.setTextInteractionFlags(Qt.TextSelectableByMouse)
            side.addWidget(label)
        self.open_button = QPushButton(_vi("Open Designer…"))
        self.open_button.setStyleSheet(
            "QPushButton {padding:9px;} QPushButton:enabled {background:#146581;color:white;border-radius:4px;}"
        )
        side.addWidget(self.open_button)
        self.optimize_button = QPushButton(_vi("Optimize in CST…"))
        self.optimize_button.clicked.connect(self.optimize)
        self.sweep_button = QPushButton(_vi("Sweep…"))
        self.sweep_button.clicked.connect(lambda *_: self.optimize(sweep=True))
        tools = QHBoxLayout()
        tools.addWidget(self.optimize_button)
        tools.addWidget(self.sweep_button)
        side.addLayout(tools)
        saved = QPushButton(_vi("Optimize design JSON / PDF…"))
        saved.clicked.connect(self.optimize_saved)
        side.addWidget(saved)
        split.addWidget(left)
        self.preview = AntennaPreviewWidget()
        self.preview.tabs.setTabText(0, _vi("TOP"))
        self.rear_index = self.preview.tabs.count()
        self.rear = page(self.preview.tabs, "BOTTOM")
        self.side_view = page(self.preview.tabs, "FRONT")
        self.match_button = QPushButton(_vi("Matching…"))
        self.match_button.clicked.connect(
            lambda: self.host.open_matching(self.current_frequency)
        )
        top.addWidget(self.match_button)
        self.dimensions = QTableWidget(0, 2)
        self.dimensions.setHorizontalHeaderLabels(_labels(["Parameter", "Value"]))
        self.dimensions.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.dimensions.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.code = QPlainTextEdit()
        self.code.setReadOnly(True)
        self.code.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.preview.tabs.addTab(self.dimensions, _vi("Dimensions"))
        self.preview.tabs.addTab(self.code, _vi("VBA"))
        split.addWidget(self.preview)
        split.setSizes([270, 630])
        split.setCollapsible(0, False)
        split.setCollapsible(1, False)
        split.setStretchFactor(1, 1)
        layout.addWidget(split, 1)
        self.search.textChanged.connect(self.refresh)
        self.family.currentIndexChanged.connect(self.refresh)
        self.items.currentItemChanged.connect(self.select)
        if hasattr(self.host, "inspect"):
            self.items.currentItemChanged.connect(self.host.inspect)
        self.items.itemDoubleClicked.connect(self.launch)
        self.open_button.clicked.connect(self.launch)
        self.refresh()

    def open_array(self):
        if self.current is None:
            return
        from gui.array_pro import ArrayPro

        try:
            dialog = ArrayPro(self.host, self.current.key, self.pro_params)
            try:
                dialog.exec()
            finally:
                dialog.deleteLater()
        except Exception as exc:
            QMessageBox.warning(self, _vi("Array Pro"), _vi(str(exc)))

    def open_fractal_pro(self):
        from gui.fractal_pro import FractalPro

        dialog = FractalPro(self.host)
        if self.current and self.current.key in library.FRACTALS:
            dialog.kind.setCurrentText(self.current.name.split()[0])
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()

    def refresh(self, *_):
        key = self.current.key if self.current else None
        matches = library.search(
            self.search.text(), self.family.currentData(), self.registry
        )
        self.count.setText(
            _vi(f"{len(matches)} / {len(self.registry.search())+len(self.extra)} templates")
        )
        self.items.blockSignals(True)
        self.items.clear()
        row = 0
        for i, spec in enumerate(matches):
            item = QListWidgetItem(_vi(spec.name))
            item.setData(Qt.UserRole, spec.key)
            item.setToolTip(_vi(spec.description))
            self.items.addItem(item)
            if spec.key == key:
                row = i
        if matches:
            self.items.setCurrentRow(row)
        self.items.blockSignals(False)
        self.select(self.items.currentItem())

    def invalidate_pro(self, *_):
        self.pro_params = None
        self.open_button.setEnabled(False)
        self.array_button.setEnabled(False)
        self.optimize_button.setEnabled(False)
        self.sweep_button.setEnabled(False)
        self.status.setText(_vi("Thông số đã thay đổi. Nhấn Tính lại trước khi tiếp tục."))
        self.preview.clear_preview("Nhấn Tính lại")
        self.match_button.setEnabled(False)
        for canvas in (self.rear, self.side_view):
            canvas.figure.clear()
            canvas.draw_idle()
        self.dimensions.setRowCount(0)
        self.code.clear()

    def select(self, item, *_):
        self.pro_params = None
        self.header.setCurrentIndex(1)
        self.header.setEnabled(item is not None)
        self.match_button.setEnabled(False)
        for canvas in (self.rear, self.side_view):
            canvas.figure.clear()
            canvas.draw_idle()
        self.current = None
        self.open_button.setEnabled(False)
        self.array_button.setEnabled(False)
        self.optimize_button.setEnabled(False)
        self.sweep_button.setEnabled(False)
        self.dimensions.setRowCount(0)
        self.code.clear()
        self.summary.clear()
        self.status.clear()
        if item is None:
            self.preview.clear_preview("No matching templates")
            self.status.setText(_vi("Thử từ khóa khác hoặc xóa bộ lọc."))
            return
        key = item.data(Qt.UserRole)
        is_pro = key in self.extra
        spec = self.extra.get(key) or self.registry.get(key)
        self.header.setCurrentIndex(0 if key in pro.TEMPLATES else 1)
        try:
            if key == library.CROSS:
                from antennas.arrays import model, output

                cross = element(key)
                values = dict(
                    frequency_ghz=cross.frequency,
                    ports=2,
                    span_mm=float(cross.bounds[1][0] * 2),
                )
                vba = output.macro(output.project(model.build(dict(nx=1), 2), cross))
            elif is_pro:
                values, vba = show_pro(
                    self, spec, library.planar(key) if key in library.FRACTALS else None
                )
            else:
                values, vba = self.registry.generate(spec.key)
            if key in library.ENTRIES and self.registry is REGISTRY:
                e = element(key, self.pro_params)
                display(self, e)
                if not is_pro and spec.preview:
                    original = spec.preview(values)
                    if not isinstance(original, dict):
                        self.preview.solids = list(original)
                self.current_frequency = e.frequency
                self.match_button.setEnabled(True)
                sub = values.get("substrate", e.data.get("substrate", ""))
                h = values.get("substrate_height_mm")
                self.info.frequency.setValue(e.frequency)
                self.info.material.clear()
                self.info.material.addItem(
                    sub or (f"εr {values.get('epsilon_r')}" if h else "—")
                )
                self.info.material.setFixedWidth(
                    self.inputs.material.sizeHint().width()
                )
                self.info.h.setSpecialValueText("—" if not h else "")
                self.info.h.setValue(h or self.info.h.minimum())
            elif getattr(spec, "preview", None):
                self.preview.set_geometry(spec.preview(values))
            else:
                self.preview.clear_preview("No geometry preview for this family")
            self.code.setPlainText(vba)
            self.dimensions.setRowCount(len(values))
            for i, (name, value) in enumerate(values.items()):
                self.dimensions.setItem(i, 0, QTableWidgetItem(_vi(name.replace("_", " "))))
                self.dimensions.setItem(
                    i,
                    1,
                    QTableWidgetItem(
                        f"{value:.8g}" if isinstance(value, float) else str(value)
                    ),
                )
            self.current = spec
            self.summary.setText(_vi(spec.family)+"  /  "+spec.key+"\n\n"+_vi(spec.description))
            freq = values.get("frequency_ghz")
            prefix = f"{freq:g} GHz  •  " if isinstance(freq, (int, float)) else ""
            self.status.setText(
                _vi(prefix
                + "Mẫu mặc định. Kiểm tra thông số trong Designer trước khi tạo trên CST.")
            )
            if is_pro:
                self.status.setText(
                    _vi(prefix + "Hình học khởi tạo. Cần kiểm tra cổng và mô phỏng RF.")
                )
            self.array_button.setEnabled(key in library.ENTRIES)
            self.open_button.setEnabled(is_pro or spec.designer is not None)
            from simulation.optimization import AXES

            self.sweep_button.setEnabled(
                key != library.CROSS and (is_pro or key in AXES)
            )
            self.optimize_button.setEnabled(
                key != library.CROSS and (is_pro or spec.key in AXES)
            )
        except Exception as exc:
            self.preview.clear_preview("Preview unavailable")
            self.status.setText(_vi(str(exc)))

    def launch(self, *_):
        if self.current and self.current.key == library.CROSS:
            return self.open_array()
        if self.current and self.current.key in library.FRACTALS:
            return self.open_fractal_pro()
        if isinstance(self.current, pro.Template):
            if self.pro_params is not None:
                from research.reconstruction_view import ReconstructionDialog

                dlg = ReconstructionDialog(self, self.pro_params, host=self.host)
                try:
                    dlg.exec()
                finally:
                    dlg.deleteLater()
            return
        if self.current and self.current.designer:
            try:
                self.current.designer(self.host)
            except Exception as exc:
                QMessageBox.warning(self, _vi("Open Designer"), _vi(str(exc)))

    def optimize(self, *_, sweep=False):
        from designs.design_manager import DesignManager
        from gui.library_opt import launch

        if sweep:
            from gui.sweep import launch
        from gui.shared_settings import defaults_for

        if not self.current:
            return
        try:
            k = self.current.key
            if k in self.extra:
                from research.reconstruction import design

                if self.pro_params is not None:
                    launch(self, design(self.pro_params), self.host.project_dir)
                return
            p = self.current.defaults()
            if k in ("rectangular", "circular"):
                m = defaults_for(
                    self.host.project_dir,
                    dict(substrate="FR4", epsilon_r=4.3, tan_delta=0.02),
                )
                if m["epsilon_r"] <= 1:
                    m.update(substrate="FR4", epsilon_r=4.3, tan_delta=0.02)
                p.update(
                    conductor=m["material"],
                    epsilon_r=m["epsilon_r"],
                    tan_delta=m["tan_delta"],
                )
                seed = DesignManager.create_design(k, p, m["substrate"])
            else:
                seed = DesignManager.create_design(
                    k, defaults_for(self.host.project_dir, p)
                )
            launch(self, seed, self.host.project_dir)
        except Exception as exc:
            QMessageBox.warning(self, _vi("Optimize"), _vi(str(exc)))

    def optimize_saved(self):
        from PySide6.QtWidgets import QFileDialog
        from designs.design_manager import DesignManager
        from gui.library_opt import launch

        name, _ = QFileDialog.getOpenFileName(
            self,
            _vi("Open design.json or best_design.json"),
            str(self.host.project_dir),
            _vi("Design (*.json)"),
        )
        if name:
            try:
                launch(self, DesignManager.load_design(name), self.host.project_dir)
            except Exception as exc:
                QMessageBox.warning(self, _vi("Optimize"), _vi(str(exc)))
