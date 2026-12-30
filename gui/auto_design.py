"""Automatic Antenna Design, sharing library previews and CST simulation setup."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)
from antennas.catalog import REGISTRY
from materials.metals import METALS
from core.config import VERSION
from designs.automatic import Requirements, recommend, save_bundle
from gui.antenna_preview import AntennaPreviewWidget
from materials.material_database import MaterialDatabase
from simulation.workflow import Setup


class AutoDesignDialog(QDialog):
    def __init__(self, host):
        super().__init__(host)
        self.host = host
        self.setWindowTitle(_vi(f"UAD {VERSION}   |   Automatic Antenna Design"))
        self.resize(1100, 705)
        self.fields = {}
        self.report = None
        layout = QHBoxLayout(self)
        left, right = QVBoxLayout(), QVBoxLayout()
        layout.addLayout(left)
        layout.addLayout(right, 1)
        inputs = QTabWidget()
        left.addWidget(inputs)
        inputs.setMaximumWidth(365)
        inputs.setMinimumWidth(330)

        def page(title):
            w = QWidget()
            inputs.addTab(w, _vi(title))
            form = QFormLayout(w)
            form.setVerticalSpacing(10)
            return form

        def number(key, label, lo, hi, step, decimals=3):
            box = QDoubleSpinBox()
            box.setDecimals(decimals)
            box.setRange(lo, hi)
            box.setSingleStep(step)
            box.setValue(getattr(Requirements, key))
            box.valueChanged.connect(self.invalidate)
            self.fields[key] = box
            form.addRow(_vi(label), box)
            return box

        def combo(key, label, items):
            box = _VN_QComboBox()
            for item, code in items:
                box.addItem(item, code)
            self.fields[key] = box
            box.currentIndexChanged.connect(self.invalidate)
            form.addRow(_vi(label), box)
            return box

        form = page("Yêu cầu")
        number("frequency_ghz", "Tần số (GHz)", 0.01, 100, 0.1, 6)
        number("bandwidth_mhz", "Băng thông (MHz)", 0.01, 200000, 10)
        number("gain_dbi", "Gain tối thiểu (dBi)", -30, 60, 1, 1)
        number("s11_db", "S11 tối đa (dB)", -100, -0.1, 1, 1)
        auto = [("Tự động", "auto")]
        combo(
            "pattern",
            "Bức xạ",
            auto
            + [
                ("Đa hướng XY", "omni"),
                ("Định hướng", "directional"),
                ("Broadside (+Z)", "broadside"),
                ("End-fire (+X)", "endfire"),
            ],
        )
        combo(
            "construction",
            "Kết cấu",
            auto + [("PCB", "pcb"), ("Thanh kim loại", "rod")],
        )
        combo("ground", "Mặt đất", auto + [("Bắt buộc", "yes"), ("Không có", "no")])
        combo(
            "priority",
            "Ưu tiên",
            [("Theo gain", "standard"), ("Gọn nhất", "compact"), ("Thấp nhất", "low")],
        )
        for axis in "xyz":
            number(
                "max_" + axis + "_mm", "Max " + axis.upper() + " (mm)", 0, 100000, 1
            ).setSpecialValueText("Không giới hạn")
        form.addRow(_vi(QLabel(_vi("Phân cực tuyến tính   •   Chỉnh cổng khi mô phỏng"))))
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setStyleSheet(
            "padding: 8px; border: 1px solid #638fa7; border-radius: 4px"
        )
        form.addRow(_vi(self.summary))
        form = page("Vật liệu")
        metal = combo("conductor", "Kim loại", [(n, n) for n in METALS])
        metal.setCurrentText("Copper")
        form.addRow(
            _vi(QLabel(_vi("Cu • Đồng    Al • Nhôm    Ag • Bạc\nAu • Vàng    Brass • Đồng thau")))
        )
        self.materials = {
            m["name"]: m
            for m in MaterialDatabase().list_materials("dielectric")
            if m["epsilon_r"] > 1
        }
        self.material = combo(
            "substrate",
            "Điện môi",
            [("Tùy chỉnh", "Custom")] + [(n, n) for n in self.materials],
        )
        number("epsilon_r", "εr", 1.0001, 1000, 0.1, 5)
        number("tan_delta", "tan δ", 0, 0.999999, 0.001, 6)
        number("substrate_height_mm", "Độ dày đế (mm)", 0.0001, 100, 0.1, 5)
        number("copper_thickness_mm", "Dày kim loại (mm)", 0.0001, 10, 0.005, 5)
        form.addRow(_vi(QLabel(_vi("Điện môi và độ dày chỉ áp dụng cho PCB."))))
        self.material.currentIndexChanged.connect(self.apply_material)
        self.material.setCurrentIndex(max(0, self.material.findData("FR4")))
        from gui.shared_settings import remember

        remember(metal, host.project_dir, "metal")
        remember(self.material, host.project_dir, "substrate")
        self.calculate_button = QPushButton(_vi("Tính và chọn anten"))
        self.calculate_button.setDefault(True)
        self.calculate_button.setMinimumHeight(38)
        self.calculate_button.clicked.connect(self.calculate)
        left.addWidget(self.calculate_button)
        self.status = QLabel()
        self.status.setWordWrap(True)
        right.addWidget(self.status)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            _labels(["Loại anten", "X (mm)", "Y (mm)", "Z (mm)", "Kết quả"])
        )
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(
            0, QHeaderView.ResizeToContents
        )
        self.table.verticalHeader().setDefaultSectionSize(26)
        self.table.setFixedHeight(166)
        self.table.currentCellChanged.connect(self.select)
        right.addWidget(self.table)
        self.reason = QLabel()
        self.reason.setWordWrap(True)
        right.addWidget(self.reason)
        self.tabs = QTabWidget()
        self.preview = AntennaPreviewWidget()
        self.preview.side_by_side = True
        self.details = QPlainTextEdit()
        self.details.setReadOnly(True)
        self.tabs.addTab(self.preview, _vi("Hình học"))
        self.tabs.addTab(self.details, _vi("Kích thước và cách chọn"))
        right.addWidget(self.tabs, 1)
        actions = QHBoxLayout()
        right.addLayout(actions)
        self.save_button = QPushButton(_vi("Lưu thiết kế + bảng chọn"))
        self.setup_button = QPushButton(_vi("Simulation Setup…"))
        self.save_button.clicked.connect(lambda: self.export(False))
        self.setup_button.clicked.connect(lambda: self.export(True))
        actions.addWidget(self.save_button)
        actions.addWidget(self.setup_button)
        self.optimize_button = QPushButton(_vi("Optimize in CST…"))
        self.optimize_button.clicked.connect(self.optimize)
        actions.addWidget(self.optimize_button)
        self.calculate()

    def apply_material(self):
        data = self.materials.get(self.material.currentData())
        for key in ("epsilon_r", "tan_delta"):
            self.fields[key].setEnabled(data is None)
            if data:
                self.fields[key].setValue(data[key])

    def invalidate(self, *_):
        if self.report is None:
            return
        self.report = None
        self.table.setRowCount(0)
        self.status.setText(_vi("Đầu vào đã thay đổi. Bấm Tính và chọn anten."))
        self.reason.clear()
        self.summary.clear()
        self.details.clear()
        self.preview.clear_preview("Recalculate")
        self.save_button.setEnabled(False)
        self.setup_button.setEnabled(False)
        self.optimize_button.setEnabled(False)

    def calculate(self):
        self.invalidate()
        values = {
            key: box.currentData() if isinstance(box, QComboBox) else box.value()
            for key, box in self.fields.items()
        }
        try:
            self.report = recommend(Requirements(**values))
        except ValueError as exc:
            self.status.setText(_vi(str(exc)))
            return
        low, high = self.report["band_ghz"]
        name = self.report["recommended"]
        title = "Đề xuất " + REGISTRY.get(name).name if name else "Không có mẫu phù hợp"
        self.status.setText(
            _vi(f"<b>{title}</b>   •   {low:g} – {high:g} GHz   •   Cần mô phỏng để xác nhận gain, S11 và băng thông.")
        )
        self.table.setRowCount(len(self.report["candidates"]))
        for i, row in enumerate(self.report["candidates"]):
            sizes = (
                [f"{x:.4f}" for x in row["size_mm"]] if row["size_mm"] else ["—"] * 3
            )
            result = "Loại" if row["errors"] else ("Đề xuất" if i == 0 else "Thay thế")
            for j, val in enumerate([REGISTRY.get(row["kind"]).name, *sizes, result]):
                item = QTableWidgetItem(val)
                item.setToolTip(_vi(", ".join(row["errors"]) or row["note"]))
                self.table.setItem(i, j, item)
        self.table.selectRow(0)

    def select(self, index, *_):
        if self.report is None or index < 0:
            return
        row = self.report["candidates"][index]
        valid = not row["errors"]
        self.save_button.setEnabled(valid)
        self.setup_button.setEnabled(valid)
        self.optimize_button.setEnabled(valid)
        self.reason.setText(
            _vi(row["note"] + (" Loại vì " + ", ".join(row["errors"]) if not valid else ""))
        )
        design = row["design"]
        lines = [self.report["rule"], self.reason.text(), ""]
        if design:
            dims = design["calculated_dimensions"]
            lines.append(
                design["material_name"]
                + " • "
                + self.report["requirements"]["conductor"]
            )
            lines.extend(
                f"{k:<27} {v:.6f}" if isinstance(v, float) else f"{k:<27} {v}"
                for k, v in dims.items()
            )
            self.preview.set_geometry(REGISTRY.get(row["kind"]).preview(dims))
        else:
            self.preview.clear_preview("Invalid geometry")
        if design:
            keys = {
                "rectangular": ["patch_length_mm", "patch_width_mm", "feed_width_mm"],
                "circular": ["patch_radius_mm", "ground_radius_mm"],
                "dipole": ["arm_length_mm", "gap_mm", "total_length_mm"],
                "monopole": ["rod_length_mm", "gap_mm", "ground_length_mm"],
                "yagi": ["reflector_mm", "driven_mm", "director_mm"],
            }[row["kind"]]
            self.summary.setText(
                _vi("<b>"
                + REGISTRY.get(row["kind"]).name
                + "</b><br>"
                + "<br>".join(
                    f"{key[:-3].replace('_', ' ')} &nbsp; {dims[key]:.4f} mm"
                    for key in keys
                ))
            )
        if not design:
            self.summary.clear()
        self.details.setPlainText(_vi("\n".join(lines)))

    def sync_material(self, dialog):
        controls = dialog.materials
        old = self.report["candidates"][self.table.currentRow()]["kind"]
        self.fields["conductor"].setCurrentText(controls.metal.currentText())
        item = controls.board.currentData()
        if item:
            self.material.setCurrentIndex(self.material.findData(item["name"]))
        if not self.report:
            self.calculate()
            if self.report:
                for i, c in enumerate(self.report["candidates"]):
                    if c["kind"] == old:
                        self.table.selectRow(i)
                        break

    def optimize(self):
        from gui.optimizer import Optimizer

        seed = self.report["candidates"][self.table.currentRow()]["design"]
        dialog = Optimizer(
            self,
            seed,
            Requirements(**self.report["requirements"]),
            self.host.project_dir,
        )
        try:
            dialog.exec()
            self.sync_material(dialog)
        finally:
            dialog.deleteLater()

    def export(self, simulate):
        try:
            from gui.shared_settings import prefs

            self.report["port_ohm"] = prefs(self.host.project_dir).value(
                "port_ohm", 50.0, type=float
            )
            path = save_bundle(
                self.host.project_dir / "antenna_designs",
                self.report,
                self.table.currentRow(),
            )
            self.host.note(str(path))
            if not simulate:
                QMessageBox.information(self, _vi("Đã lưu"), _vi(str(path)))
                return
            dialog = Setup(self.host)
            try:
                dialog.load_file(path)
                low, high = self.report["band_ghz"]
                dialog.low.setValue(low)
                dialog.high.setValue(high)
                from gui.shared_settings import restore_monitors

                restore_monitors(
                    self.host.project_dir,
                    dialog.freqs,
                    dialog.dim["frequency_ghz"],
                    low,
                    high,
                )
                dialog.preview()
                dialog.build()
                dialog.exec()
                self.sync_material(dialog)
            finally:
                dialog.deleteLater()
        except Exception as exc:
            QMessageBox.warning(self, _vi("Automatic Design"), _vi(str(exc)))
