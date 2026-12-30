from gui.vi_qt import toolbar as _toolbar
"""Review automatic feature proposals before allocating solver runs."""
from core.vi import vi as _vi, labels as _labels

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QAbstractItemView,
    QHeaderView,
    QSplitter,
    QWidget,
)
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from gui.qt_canvas import PreviewCanvas
from research.local_features import NAMES, keys
from research.pdf_port import labels, pitch


class FeatureDialog(QDialog):
    def __init__(self, parent, p, features, selected, bound):
        super().__init__(parent)
        self.features = features
        self.setWindowTitle(_vi("UAD  •  Chi tiết hình học PDF"))
        self.resize(1120, 590)
        layout = QVBoxLayout(self)
        sx, sy = pitch(p)
        layout.addWidget(
            QLabel(
                _vi(f"<b>{len(features)} chi tiết đề xuất</b>　 •　 X {sx:.4g} mm/px　 Y {sy:.4g} mm/px　 •　 Dấu + là tiếp điểm cổng")
            )
        )
        split = QSplitter()
        layout.addWidget(split, 1)
        panel = QWidget()
        left = QVBoxLayout(panel)
        left.setContentsMargins(0, 0, 0, 0)
        fig = Figure()
        self.canvas = PreviewCanvas(fig)
        self.canvas.enable_pointer_zoom()
        left.addWidget(_toolbar(self.canvas, self))
        left.addWidget(self.canvas, 1)
        split.addWidget(panel)
        ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
        m = labels(p) > 0
        h, w = m.shape
        ax.imshow(
            m,
            cmap="Blues",
            extent=(0, w, h, 0),
            interpolation="nearest",
            vmin=0,
            vmax=1.3,
        )
        ax.axis("off")
        self.art = []
        for f in features:
            l, t, r, b = f["box"]
            color = dict(
                F="#ee4086", N="#d24900", B="#6732b4", I="#007c70", S="#008374"
            )[f["kind"]]
            rect = ax.add_patch(
                Rectangle((l, t), r - l, b - t, fill=False, ec=color, lw=1.4)
            )
            label = ax.text(
                (l + r) / 2,
                (t + b) / 2,
                _vi(f["id"]),
                color="white",
                ha="center",
                va="center",
                fontsize=8,
                bbox=dict(facecolor=color, edgecolor="none", pad=1),
            )
            self.art.append((rect, label))
        for x, y in p["feed_px"]:
            ax.plot(x + 0.5, y + 0.5, "+", color="#ffca28", markersize=12, mew=2)
        self.table = table = QTableWidget(len(features), 6)
        table.setHorizontalHeaderLabels(
            _labels(["Mã", "Loại", "X (mm)", "Y (mm)", "Tối ưu X", "Tối ưu Y"])
        )
        table.verticalHeader().hide()
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setSelectionMode(QAbstractItemView.SingleSelection)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setAlternatingRowColors(True)
        split.addWidget(table)
        split.setSizes([525, 560])
        for i, f in enumerate(features):
            for j, text in enumerate(
                [f["id"], NAMES[f["kind"]], *(f"{v:.4f}" for v in f["mm"])]
            ):
                table.setItem(i, j, QTableWidgetItem(text))
            for j, key in enumerate(keys(f)):
                n = f["box"][j + 2] - f["box"][j]
                item = QTableWidgetItem(f"{100/n:.2f}%")
                item.setToolTip(_vi(f"{key} • {n} px • cần ít nhất {100/n:.4g}%"))
                item.setCheckState(Qt.Checked if key in selected else Qt.Unchecked)
                if 100 / n > bound + 1e-9 and key not in selected:
                    item.setFlags(Qt.NoItemFlags)
                table.setItem(i, j + 4, item)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        table.currentCellChanged.connect(self.highlight)
        if features:
            table.setCurrentCell(0, 0)
        layout.addWidget(
            QLabel(
                _vi(f"Chọn dòng để định vị. % trong bảng là bước 1 pixel. Ô mờ vượt giới hạn ±{bound:g}%. Bỏ hết để quay lại tối ưu toàn hình.")
            )
        )
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.note = QLabel()
        bar.addWidget(self.note, 1)
        table.itemChanged.connect(self.summary)
        self.summary()
        for title, fn in [
            ("Chọn tất cả", lambda: self.mark(True)),
            ("Bỏ hết", lambda: self.mark(False)),
            ("Hủy", self.reject),
            ("Áp dụng", self.accept),
        ]:
            btn = QPushButton(_vi(title))
            btn.clicked.connect(fn)
            bar.addWidget(btn)

    def highlight(self, row, *_):
        for i, (rect, label) in enumerate(self.art):
            rect.set_linewidth(3 if row == i else 1.2)
            rect.set_edgecolor(
                "#ffbb00" if row == i else label.get_bbox_patch().get_facecolor()
            )
            label.set_alpha(1 if row == i else 0.75)
            label.set_zorder(6 if row == i else 3)
        self.canvas.draw_idle()

    def mark(self, on):
        self.table.blockSignals(True)
        for i in range(len(self.features)):
            for j in (4, 5):
                item = self.table.item(i, j)
                item.setCheckState(
                    Qt.Checked
                    if on and item.flags() & Qt.ItemIsEnabled
                    else Qt.Unchecked
                )
        self.table.blockSignals(False)
        self.summary()

    def selected(self):
        return tuple(
            key
            for i, f in enumerate(self.features)
            for j, key in enumerate(keys(f))
            if self.table.item(i, j + 4).checkState() == Qt.Checked
        )

    def summary(self, *_):
        n = len(self.selected())
        self.note.setText(
            _vi(f"{n} biến  •  Một vòng hai hướng dự kiến tối đa {1+2*n} lượt kể cả mẫu gốc.")
        )
