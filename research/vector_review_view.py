from gui.vi_qt import toolbar as _toolbar
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox
from PySide6.QtWidgets import (
    QDialog,
    QComboBox,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QDoubleSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QAbstractItemView,
    QPushButton,
    QHeaderView,
)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from gui.qt_canvas import PreviewCanvas
from .vector_review import compare, draw, recommend


class ReviewDialog(QDialog):
    def __init__(self, parent, p):
        super().__init__(parent)
        self.setWindowTitle(_vi("UAD • So sánh dung sai vector"))
        self.resize(890, 730)
        self.rows = list(compare(p))
        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(
                _vi("So với mặt nạ sau làm thẳng. Sai khác = (thừa + thiếu) / diện tích mặt nạ. Xét mặt có sai khác lớn nhất.")
            )
        )
        bar = QHBoxLayout()
        layout.addLayout(bar)
        bar.addWidget(QLabel(_vi("Ngưỡng gợi ý")))
        self.limit = QDoubleSpinBox()
        self.limit.setRange(0, 100)
        self.limit.setSuffix(" %")
        self.limit.setValue(1)
        bar.addWidget(self.limit)
        self.mode = _VN_QComboBox()
        self.mode.addItems(["Ít đỉnh nhất", "Ít cạnh xiên khi giảm đỉnh"])
        self.mode.setToolTip(
            _vi("Với hình vuông góc, ưu tiên ít cạnh xiên trong các mức giảm được số đỉnh so với 0 px.")
        )
        bar.addWidget(self.mode)
        self.hint = QLabel()
        bar.addWidget(self.hint, 1)
        self.table = t = QTableWidget(len(self.rows), 6)
        t.setHorizontalHeaderLabels(
            _labels(["Dung sai (px)", "Đỉnh", "Lỗ", "Cạnh xiên", "Sai khác (%)", "Ghi chú"])
        )
        t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        t.setSelectionBehavior(QAbstractItemView.SelectRows)
        t.setSelectionMode(QAbstractItemView.SingleSelection)
        t.setEditTriggers(QAbstractItemView.NoEditTriggers)
        t.setFixedHeight(42 + len(self.rows) * t.verticalHeader().defaultSectionSize())
        for i, (r, _) in enumerate(self.rows):
            s = r.get("stats", {})
            values = [
                f"{r['tolerance_px']:g}",
                s.get("vertices", "–"),
                s.get("holes", "–"),
                s.get("diagonal", "–"),
                "–" if "error" in r else f"{r['worst_pct']:.4f}",
                (
                    "Lỗi"
                    if "error" in r
                    else "Hiện tại" if r["tolerance_px"] == p["vector_tol"] else ""
                ),
            ]
            for j, value in enumerate(values):
                t.setItem(i, j, QTableWidgetItem(str(value)))
        layout.addWidget(t)
        self.detail = QLabel()
        self.detail.setWordWrap(True)
        layout.addWidget(self.detail)
        self.canvas = PreviewCanvas(Figure(figsize=(7, 4)))
        self.canvas.enable_pointer_zoom()
        self.toolbar = _toolbar(self.canvas, self)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas, 1)
        buttons = QHBoxLayout()
        layout.addLayout(buttons)
        buttons.addStretch()
        self.apply = QPushButton(_vi("Áp dụng dòng đang chọn"))
        self.apply.clicked.connect(self.accept)
        buttons.addWidget(self.apply)
        cancel = QPushButton(_vi("Hủy"))
        cancel.clicked.connect(self.reject)
        buttons.addWidget(cancel)
        t.currentCellChanged.connect(self.show_row)
        self.limit.valueChanged.connect(self.suggest)
        self.mode.currentIndexChanged.connect(self.suggest)
        self.suggest()

    def suggest(self):
        i = recommend(self.rows, self.limit.value(), self.mode.currentIndex() == 1)
        if i is None:
            self.hint.setText(_vi("Không có mức đạt ngưỡng."))
            i = 0
        else:
            self.hint.setText(_vi(f"Gợi ý {self.rows[i][0]['tolerance_px']:g} px"))
        self.table.setCurrentCell(i, 0)

    def show_row(self, i, *_):
        r, maps = self.rows[i]
        self.apply.setEnabled(bool(maps))
        self.tolerance = r["tolerance_px"]
        self.canvas.figure.clear()
        if maps:
            self.detail.setText(
                _vi("   |   ".join(
                    f"{side.upper()}  +{v['added_mm2']:.5g} / −{v['lost_mm2']:.5g} mm²  ({v['difference_pct']:.4f} %)"
                    for side, v in r["layers"].items()
                ))
            )
            draw(self.canvas.figure, maps)
        else:
            self.detail.setText(_vi(r["error"]))
        self.toolbar.update()
        self.canvas.draw_idle()
