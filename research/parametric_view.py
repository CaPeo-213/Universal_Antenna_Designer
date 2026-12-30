from gui.vi_qt import toolbar as _toolbar
"""Parameter and constraint authoring for reconstructed copper."""
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox

import csv
from copy import deepcopy
import numpy as np
from shapely import Polygon
from shapely.plotting import plot_polygon
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QLineEdit,
    QDoubleSpinBox,
    QSpinBox,
    QFormLayout,
    QTableWidget,
    QTableWidgetItem,
    QAbstractItemView,
    QHeaderView,
    QFileDialog,
    QWidget,
    QScrollArea,
)
from gui.qt_canvas import PreviewCanvas
from .vector_edit import snapshot
from .vector_geometry import model
from .vector_export import scene
from .parametric import TYPES, DIMS, SINGLE, points, measure, parameters, sweep
from .pdf_port import extents


def dimension(ax, data, r):
    a, b = points(data, r["at"])
    i, j, k = r["at"]
    t = r["type"]
    xy = np.array(data[i]["rings"][j])
    lo, hi = xy.min(0), xy.max(0)
    text = TYPES[t]
    if t in DIMS:
        text = f"{r['name']} = {r['value']:g} mm"
    if t == "width":
        a, b = (lo[0], hi[1]), hi
    if t == "height":
        a, b = (hi[0], lo[1]), hi
    if t not in SINGLE:
        c, d = points(data, r["ref"])
        if t == "gap_x":
            b = (c[0], a[1])
        elif t == "gap_y":
            b = (a[0], c[1])
        elif t.startswith("mirror"):
            b = c
        else:
            ax.plot(*zip(c, d), color="#92400e", lw=2)
    mid = (np.asarray(a) + b) / 2
    ax.annotate(
        _vi(""), xy=a, xytext=b, arrowprops=dict(arrowstyle="<->", color="#6d28d9", lw=1.6)
    )
    vertical = abs(a[1] - b[1]) > abs(a[0] - b[0])
    ax.annotate(
        _vi(text),
        mid,
        xytext=(10, 0) if vertical else (0, 10),
        textcoords="offset points",
        rotation=90 if vertical else 0,
        ha="center",
        va="center",
        fontsize=9,
        color="#51238d",
        bbox=dict(boxstyle="round,pad=.22", fc="white", ec="#d8c9f3", alpha=0.95),
    )


def spin():
    w = QDoubleSpinBox()
    w.setRange(0, 1e7)
    w.setDecimals(6)
    w.setSingleStep(0.1)
    w.setKeyboardTracking(False)
    return w


class ParameterDialog(QDialog):
    def __init__(self, parent, p):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD • Tham số hình học"))
        self.resize(1160, 735)
        self.p = dict(p)
        self.spec = deepcopy(
            p.get("parametric") or dict(base=snapshot(model(p)), rules=[])
        )
        self.current = dict(p)
        self.data = deepcopy(p.get("edited_mm", self.spec["base"]))
        self.ref = None
        self.active = -1
        root = QVBoxLayout(self)
        row = QHBoxLayout()
        root.addLayout(row, 1)
        main = QVBoxLayout()
        row.addLayout(main, 1)
        self.canvas = PreviewCanvas(Figure(figsize=(6, 5)))
        self.canvas.enable_pointer_zoom()
        self.ax = self.canvas.figure.add_subplot()
        self.toolbar = _toolbar(self.canvas, self)
        main.addWidget(self.toolbar)
        main.addWidget(self.canvas, 1)
        main.addWidget(
            QLabel(
                _vi("Chọn đỉnh bằng chuột trái • Lăn để zoom • Kéo nút giữa để dịch • Nhấp đúp nút giữa để đặt lại")
            )
        )
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(390)
        panel = QWidget()
        scroll.setWidget(panel)
        row.addWidget(scroll)
        side = QVBoxLayout(panel)
        form = QFormLayout()
        side.addLayout(form)
        self.ring = _VN_QComboBox()
        for i, q in enumerate(self.data):
            for j, xy in enumerate(q["rings"]):
                self.ring.addItem(
                    f"{q['layer'].upper()} • Vùng {i+1}" + (f" • Khe {j}" if j else ""),
                    [i, j],
                )
        form.addRow(_vi("Đường bao"), self.ring)
        self.vertex = QSpinBox()
        self.vertex.setMinimum(1)
        form.addRow(_vi("Đỉnh đầu"), self.vertex)
        self.kind = _VN_QComboBox()
        for t, label in TYPES.items():
            self.kind.addItem(label, t)
        form.addRow(_vi("Ràng buộc"), self.kind)
        self.name = QLineEdit("W")
        self.value = spin()
        form.addRow(_vi("Tên biến"), self.name)
        form.addRow(_vi("Giá trị (mm)"), self.value)

        def buttons(layout, *items):
            line = QHBoxLayout()
            layout.addLayout(line)
            out = []
            for text, callback in items:
                btn = QPushButton(_vi(text))
                btn.setAutoDefault(False)
                btn.clicked.connect(lambda checked=False, fn=callback: fn())
                line.addWidget(btn)
                out.append(btn)
            return out

        self.ref_label = QLabel(_vi("Chưa chọn mốc"))
        side.addWidget(self.ref_label)
        buttons(side, ("Lấy mốc tại đỉnh này", self.mark), ("Thêm ràng buộc", self.add))
        side.addWidget(QLabel(_vi("Chọn dòng rồi đổi giá trị để cập nhật ngay")))
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(_labels(["Biến", "Loại", "mm"]))
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setMinimumHeight(130)
        side.addWidget(self.table, 1)
        self.control = spin()
        side.addWidget(self.control)
        buttons(side, ("Xóa dòng", self.remove), ("Khôi phục khi mở", self.reset))
        side.addWidget(QLabel(_vi("Quét hình học • Từ / Đến (mm) / Số mẫu")))
        sweepbar = QHBoxLayout()
        side.addLayout(sweepbar)
        self.start, self.end, self.count = spin(), spin(), QSpinBox()
        self.count.setRange(2, 101)
        self.count.setValue(5)
        for w in (self.start, self.end, self.count):
            sweepbar.addWidget(w)
        self.export = buttons(side, ("Kiểm tra và xuất CSV…", self.export_sweep))[0]
        self.status = QLabel()
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        self.apply, _ = buttons(root, ("Áp dụng", self.commit), ("Hủy", self.reject))
        self.ring.currentIndexChanged.connect(self.choose)
        self.vertex.valueChanged.connect(self.pick)
        self.kind.currentIndexChanged.connect(self.suggest)
        self.table.currentCellChanged.connect(self.select)
        self.control.valueChanged.connect(self.update_value)
        self.canvas.mpl_connect("button_press_event", self.click)
        self.initial = deepcopy(self.spec)
        self.choose()
        self.fill()

    def key(self):
        return list(self.ring.currentData()) + [self.vertex.value() - 1]

    def choose(self, *args):
        i, j = self.ring.currentData()
        self.vertex.blockSignals(True)
        self.vertex.setRange(1, len(self.data[i]["rings"][j]))
        self.vertex.setValue(1)
        self.vertex.blockSignals(False)
        self.suggest()
        self.paint(True)

    def pick(self, *args):
        self.suggest()
        self.paint()

    def suggest(self, *args):
        t = self.kind.currentData()
        self.name.setEnabled(t in DIMS)
        self.value.setEnabled(t in DIMS)
        if t in DIMS:
            n = ["W", "L", "L1", "Gap", "Gap"][DIMS.index(t)]
            taken = {r.get("name") for r in self.spec["rules"]}
            base = n
            index = 1
            while n in taken:
                n = base + str(index)
                index += 1
            self.name.setText(n)
            self.value.setValue(
                measure(self.data, dict(type=t, at=self.key(), ref=self.ref))
                if t in SINGLE or self.ref
                else 0
            )

    def mark(self):
        self.ref = self.key()
        self.ref_label.setText(
            _vi(f"Mốc • {self.ring.currentText()} • Đỉnh {self.ref[2]+1}")
        )
        self.pick()

    def click(self, e):
        if e.button != 1 or self.toolbar.mode or e.inaxes != self.ax:
            return
        xy = self.ax.transData.transform([pt for key, pt in self.targets])
        dist = np.linalg.norm(xy - [e.x, e.y], axis=1)
        if dist.min() > 12:
            return
        key = self.targets[int(dist.argmin())][0]
        self.goto(key)

    def goto(self, key):
        idx = next(
            i
            for i in range(self.ring.count())
            if list(self.ring.itemData(i)) == key[:2]
        )
        old = self.data[self.key()[0]]["layer"]
        self.ring.blockSignals(True)
        self.ring.setCurrentIndex(idx)
        self.ring.blockSignals(False)
        i, j, k = key
        self.vertex.blockSignals(True)
        self.vertex.setRange(1, len(self.data[i]["rings"][j]))
        self.vertex.setValue(k + 1)
        self.vertex.blockSignals(False)
        self.suggest()
        self.paint(old != self.data[i]["layer"])

    def paint(self, reset=False):
        ax = self.ax
        limits = ax.get_xlim(), ax.get_ylim()
        ax.clear()
        ax.set_aspect("equal")
        ax.set_facecolor("#f6f9fb")
        ax.grid(alpha=0.18)
        ax.set_axisbelow(True)
        key = self.key()
        side = self.data[key[0]]["layer"]
        self.targets = []
        for i, q in enumerate(self.data):
            if q["layer"] != side:
                continue
            rings = q["rings"]
            plot_polygon(
                Polygon(rings[0], rings[1:]),
                ax=ax,
                add_points=False,
                facecolor="#f3c47e" if i == key[0] else "#dce6ee",
                edgecolor="#604829",
            )
            for j, xy in enumerate(rings):
                self.targets.extend(([i, j, k], pt) for k, pt in enumerate(xy))
                ax.plot(*zip(*xy), ".", color="#345777", ms=4)
        a, b = points(self.data, key)
        ax.plot(*zip(a, b), color="#008b70", lw=3)
        ax.plot(*a, "o", color="#c13820")
        if self.ref and self.data[self.ref[0]]["layer"] == side:
            ax.plot(*points(self.data, self.ref)[0], "s", color="#275bd5")
        for r in self.spec["rules"]:
            if self.data[r["at"][0]]["layer"] == side:
                dimension(ax, self.data, r)
        ax.set_xlabel(_vi("X (mm)"))
        ax.set_ylabel(_vi("Y (mm)"))
        if reset:
            w, h = extents(self.p)
            pad = self.p["padding_mm"]
            ax.set_xlim(-(w / 2 + pad) * 1.22, (w / 2 + pad) * 1.22)
            ax.set_ylim(-(h / 2 + pad) * 1.22, (h / 2 + pad) * 1.22)
            ax._uad_home = ax.viewLim.get_points().copy()
            self.toolbar.update()
        else:
            ax.set_xlim(*limits[0])
            ax.set_ylim(*limits[1])
        self.canvas.draw_idle()

    def fill(self):
        table = self.table
        table.blockSignals(True)
        rules = self.spec["rules"]
        table.setRowCount(len(rules))
        for row, r in enumerate(rules):
            for col, v in enumerate(
                [
                    r.get("name", "—"),
                    TYPES[r["type"]],
                    f"{r['value']:g}" if "value" in r else "—",
                ]
            ):
                table.setItem(row, col, QTableWidgetItem(v))
        index = len(rules) - 1
        if rules:
            table.setCurrentCell(index, 0)
        table.blockSignals(False)
        self.select(index)

    def select(self, row, *args):
        self.active = row
        r = self.spec["rules"][row] if row >= 0 else {}
        self.control.setEnabled("value" in r)
        self.export.setEnabled("value" in r)
        if r:
            self.goto(r["at"])
            v = r.get("value", 0)
            self.control.blockSignals(True)
            self.control.setValue(v)
            self.control.blockSignals(False)
            self.start.setValue(v * 0.95)
            self.end.setValue(v * 1.05)
        else:
            self.pick()

    def trial(self, spec):
        try:
            p = (
                parameters(self.p, spec)
                if spec["rules"]
                else dict(self.p, edited_mm=deepcopy(spec["base"]))
            )
            if not spec["rules"]:
                p.pop("parametric", None)
            model(p)
        except ValueError as e:
            self.status.setText(_vi(str(e)))
            return False
        self.status.setText(_vi("Đã cập nhật hình học • Kích thước tính bằng mm"))
        self.current = p
        self.spec = spec
        self.data = p["edited_mm"]
        return True

    def add(self):
        t = self.kind.currentData()
        r = dict(type=t, at=self.key())
        if t not in SINGLE:
            if self.ref is None:
                self.status.setText(_vi("Chọn đỉnh hoặc cạnh chuẩn rồi nhấn Lấy mốc."))
                return
            r["ref"] = self.ref
        if t in DIMS:
            r.update(name=self.name.text().strip(), value=self.value.value())
        spec = deepcopy(self.spec)
        spec["rules"].append(r)
        if self.trial(spec):
            self.fill()

    def update_value(self, v):
        if self.active < 0:
            return
        spec = deepcopy(self.spec)
        rule = spec["rules"][self.active]
        old = rule["value"]
        for r in spec["rules"]:
            if r.get("name") == rule["name"]:
                r["value"] = v
        if self.trial(spec):
            for row, r in enumerate(spec["rules"]):
                if r.get("name") == rule["name"]:
                    self.table.item(row, 2).setText(f"{v:g}")
            self.pick()
        else:
            self.control.blockSignals(True)
            self.control.setValue(old)
            self.control.blockSignals(False)

    def remove(self):
        if self.active >= 0:
            spec = deepcopy(self.spec)
            spec["rules"].pop(self.active)
            if self.trial(spec):
                self.fill()

    def reset(self):
        if self.trial(deepcopy(self.initial)):
            self.fill()

    def export_sweep(self):
        name = self.spec["rules"][self.active]["name"]
        path, _ = QFileDialog.getSaveFileName(
            self, _vi("Quét kích thước"), name + ".csv", _vi("CSV (*.csv)")
        )
        if not path:
            return
        try:
            rows = list(
                sweep(
                    self.current,
                    name,
                    self.start.value(),
                    self.end.value(),
                    self.count.value(),
                )
            )
            with open(path, "w", newline="", encoding="utf-8-sig") as fp:
                w = csv.writer(fp)
                w.writerow(["variable", "mm", "status", "holes", "pattern_mm2"])
                w.writerows(rows)
            self.status.setText(
                _vi(f"{sum(row[2]=='OK' for row in rows)}/{len(rows)} mẫu hợp lệ • {path}")
            )
        except (OSError, ValueError) as e:
            self.status.setText(_vi(str(e)))

    def commit(self):
        try:
            scene(self.current)
        except ValueError as e:
            self.status.setText(_vi(str(e)))
            return
        self.accept()
