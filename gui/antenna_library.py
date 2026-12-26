"""Browse templates offline. Geometry is submitted only through the designer."""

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
from gui.antenna_preview import AntennaPreviewWidget


class AntennaLibrary(QWidget):
    def __init__(self, window, registry=REGISTRY):
        super().__init__()
        self.host = window
        self.registry = registry
        self.current = None
        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        top.addWidget(QLabel("<b>Antenna Library</b>"))
        self.search = QLineEdit()
        self.search.setClearButtonEnabled(True)
        self.search.setPlaceholderText("Search by name, ID or keyword…")
        top.addWidget(self.search, 1)
        self.family = QComboBox()
        self.family.addItem("All families", None)
        for family in sorted({s.family for s in registry.search()}):
            self.family.addItem(family, family)
        top.addWidget(self.family)
        layout.addLayout(top)
        split = QSplitter(Qt.Horizontal)
        left = QWidget()
        side = QVBoxLayout(left)
        side.setContentsMargins(0, 0, 6, 0)
        self.count = QLabel()
        side.addWidget(self.count)
        self.items = QListWidget()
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
        self.open_button = QPushButton("Open Designer…")
        self.open_button.setStyleSheet(
            "QPushButton {padding:9px;} QPushButton:enabled {background:#146581;color:white;border-radius:4px;}"
        )
        side.addWidget(self.open_button)
        self.optimize_button = QPushButton("Optimize in CST…")
        self.optimize_button.clicked.connect(self.optimize)
        side.addWidget(self.optimize_button)
        saved = QPushButton("Optimize design JSON / PDF…")
        saved.clicked.connect(self.optimize_saved)
        side.addWidget(saved)
        split.addWidget(left)
        self.preview = AntennaPreviewWidget()
        self.dimensions = QTableWidget(0, 2)
        self.dimensions.setHorizontalHeaderLabels(["Parameter", "Value"])
        self.dimensions.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.dimensions.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.code = QPlainTextEdit()
        self.code.setReadOnly(True)
        self.code.setLineWrapMode(QPlainTextEdit.NoWrap)
        self.preview.tabs.addTab(self.dimensions, "Dimensions")
        self.preview.tabs.addTab(self.code, "VBA")
        split.addWidget(self.preview)
        split.setSizes([230, 630])
        split.setCollapsible(0, False)
        split.setCollapsible(1, False)
        split.setStretchFactor(1, 1)
        layout.addWidget(split, 1)
        self.search.textChanged.connect(self.refresh)
        self.family.currentIndexChanged.connect(self.refresh)
        self.items.currentItemChanged.connect(self.select)
        self.items.itemDoubleClicked.connect(self.launch)
        self.open_button.clicked.connect(self.launch)
        self.refresh()

    def refresh(self, *_):
        key = self.current.key if self.current else None
        matches = self.registry.search(self.search.text(), self.family.currentData())
        self.count.setText(f"{len(matches)} / {len(self.registry.search())} templates")
        self.items.blockSignals(True)
        self.items.clear()
        row = 0
        for i, spec in enumerate(matches):
            item = QListWidgetItem(spec.name)
            item.setData(Qt.UserRole, spec.key)
            item.setToolTip(spec.description)
            self.items.addItem(item)
            if spec.key == key:
                row = i
        if matches:
            self.items.setCurrentRow(row)
        self.items.blockSignals(False)
        self.select(self.items.currentItem())

    def select(self, item, *_):
        self.current = None
        self.open_button.setEnabled(False)
        self.optimize_button.setEnabled(False)
        self.dimensions.setRowCount(0)
        self.code.clear()
        self.summary.clear()
        self.status.clear()
        if item is None:
            self.preview.clear_preview("No matching templates")
            self.status.setText("Thử từ khóa khác hoặc xóa bộ lọc.")
            return
        spec = self.registry.get(item.data(Qt.UserRole))
        try:
            values, vba = self.registry.generate(spec.key)
            if spec.preview:
                self.preview.set_geometry(spec.preview(values))
            else:
                self.preview.clear_preview("No geometry preview for this family")
            self.code.setPlainText(vba)
            self.dimensions.setRowCount(len(values))
            for i, (name, value) in enumerate(values.items()):
                self.dimensions.setItem(i, 0, QTableWidgetItem(name))
                self.dimensions.setItem(
                    i,
                    1,
                    QTableWidgetItem(
                        f"{value:.8g}" if isinstance(value, float) else str(value)
                    ),
                )
            self.current = spec
            self.summary.setText(f"{spec.family}  /  {spec.key}\n\n{spec.description}")
            freq = values.get("frequency_ghz")
            prefix = f"{freq:g} GHz  •  " if isinstance(freq, (int, float)) else ""
            self.status.setText(
                prefix
                + "Mẫu mặc định. Kiểm tra thông số trong Designer trước khi tạo trên CST."
            )
            self.open_button.setEnabled(spec.designer is not None)
            from simulation.optimization import AXES

            self.optimize_button.setEnabled(spec.key in AXES)
        except Exception as exc:
            self.preview.clear_preview("Preview unavailable")
            self.status.setText(str(exc))

    def launch(self, *_):
        if self.current and self.current.designer:
            try:
                self.current.designer(self.host)
            except Exception as exc:
                QMessageBox.warning(self, "Open Designer", str(exc))

    def optimize(self):
        from designs.design_manager import DesignManager
        from gui.library_opt import launch
        from gui.shared_settings import defaults_for

        if not self.current:
            return
        try:
            k = self.current.key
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
            QMessageBox.warning(self, "Optimize", str(exc))

    def optimize_saved(self):
        from PySide6.QtWidgets import QFileDialog
        from designs.design_manager import DesignManager
        from gui.library_opt import launch

        name, _ = QFileDialog.getOpenFileName(
            self,
            "Open design.json or best_design.json",
            str(self.host.project_dir),
            "Design (*.json)",
        )
        if name:
            try:
                launch(self, DesignManager.load_design(name), self.host.project_dir)
            except Exception as exc:
                QMessageBox.warning(self, "Optimize", str(exc))
