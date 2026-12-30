"""Compare dimensions per variant and highlight the original OCR position."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QPen, QColor
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QSplitter,
    QScrollArea,
)
from .recognition_view import grid, populate


class StageView(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        box = QVBoxLayout(self)
        bar = QHBoxLayout()
        box.addLayout(bar)
        self.choice = _VN_QComboBox()
        bar.addWidget(self.choice, 1)
        self.mode = _VN_QComboBox()
        self.mode.addItems(["Ảnh kích thước", "Hình học tách được", "Mặt sau"])
        self.zoom = _VN_QComboBox()
        self.zoom.addItems(["Vừa khung", "100%", "200%", "400%"])
        self.zoom.currentIndexChanged.connect(self.draw)
        bar.addWidget(self.zoom)
        bar.addWidget(self.mode)
        go = QPushButton(_vi("Mở Dimension Mapping"))
        go.clicked.connect(self.transfer)
        bar.addWidget(go)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        self.summary.setTextFormat(Qt.PlainText)
        box.addWidget(self.summary)
        split = QSplitter()
        box.addWidget(split, 1)
        self.table = grid(["Thông số", "Trục", "mm", "Nguồn"])
        split.addWidget(self.table)
        self.image = QLabel()
        self.image.setAlignment(Qt.AlignCenter)
        self.scroll = QScrollArea()
        self.scroll.setAlignment(Qt.AlignCenter)
        self.scroll.setWidget(self.image)
        split.addWidget(self.scroll)
        split.setSizes([500, 520])
        self.choice.currentIndexChanged.connect(self.select)
        self.mode.currentIndexChanged.connect(self.draw)
        self.table.currentCellChanged.connect(self.draw)
        self.setEnabled(False)

    def load(self):
        self.choice.clear()
        for j, item in enumerate(self.host.data["dimensions"]["figures"]):
            if "variant" in item:
                self.choice.addItem(f'{item["label"]}   •   Trang {item["page"]}', j)
        if not self.choice.count():
            for j, g in enumerate(self.host.data["geometry"]["figures"]):
                if g["status"] != "Skipped":
                    self.choice.addItem(
                        f'P{g["page"]} • #{g["figure"]} • {g["label"]}', j
                    )
        self.setEnabled(self.choice.count() > 0)
        if not self.choice.count():
            self.summary.setText(
                _vi("Không có bộ kích thước phù hợp. Kiểm tra Auto Mapping hoặc Math OCR.")
            )

    def select(self, *_):
        j = self.choice.currentData()
        if j is None:
            return
        self.g = self.host.data["geometry"]["figures"][j]
        if not self.g.get("stage"):
            from .math_ocr import number

            self.vals = []
            for hit in self.host.data.get("math_ocr", {}).get("items", []):
                if hit["image"] != self.g["source"] or hit["kind"] != "number":
                    continue
                parsed = number(hit["raw"])
                if not parsed:
                    continue
                value, unit = parsed
                from .dimension_text import number as convert

                self.vals.append(
                    dict(
                        box=hit["box"],
                        raw=hit["raw"],
                        mm=(
                            convert(str(value), unit.replace("µ", "μ"))
                            if unit
                            else None
                        ),
                        source=hit["method"],
                        size=hit["size"],
                    )
                )
            self.summary.setText(
                _vi("Hình ứng viên • "
                + self.g.get("caption", "")
                + " • Đối chiếu đơn vị và đường đo trong Auto Mapping.")
            )
            populate(
                self.table,
                [[v["raw"], "—", v["mm"] or "?", v["source"]] for v in self.vals],
            )
            self.draw()
            return
        s = self.g["stage"]
        self.vals = self.host.data["dimensions"]["figures"][j]["variant"]["values"]
        self.summary.setText(
            _vi(f'{s["caption"]}   •   {s["left"]:g} + {s["feed"]:g} + {s["right"]:g} = {s["size"]:g} mm. Kiểm tra nhãn và khe nhỏ trước khi dựng.')
        )
        populate(
            self.table,
            [[a["role"], a["axis"], f'{a["mm"]:g}', a["source"]] for a in self.vals],
        )
        self.draw()

    def draw(self, *_):
        if self.choice.currentData() is None:
            return
        view = self.mode.currentIndex()
        s = self.g.get("stage", {})
        path = (
            (self.g["overlay"] or self.g["source"])
            if view
            else s.get("image", self.g["source"])
        )
        if view == 2:
            rear = s.get("back") or self.g.get("back")
            if not rear:
                from .stages import parse_text

                full = (
                    s
                    and parse_text(self.host.data["pages"])["full"]
                    and "optim" not in s["caption"].lower()
                )
                self.image.setText(
                    _vi("Mặt đất kín theo mô tả" if full else "Chưa ghép được mặt sau")
                )
                self.image.adjustSize()
                return
            path = rear["image"]
        pic = QPixmap(str(self.host.out / path))
        i = self.table.currentRow()
        if (
            not view
            and 0 <= i < len(self.vals)
            and self.vals[i].get("box")
            and not pic.isNull()
        ):
            x, y, r, b = self.vals[i]["box"]
            if "size" in self.vals[i]:
                w, h = self.vals[i]["size"]
                x, r = round(x * pic.width() / w), round(r * pic.width() / w)
                y, b = round(y * pic.height() / h), round(b * pic.height() / h)
            p = QPainter(pic)
            p.setPen(QPen(QColor("#0875f3"), 3))
            p.drawRect(x - 4, y - 4, r - x + 8, b - y + 8)
            p.end()
        k = self.zoom.currentIndex()
        size = (
            (pic.width() * 2 ** (k - 1), pic.height() * 2 ** (k - 1))
            if k
            else (425, 405)
        )
        self.image.setPixmap(
            pic.scaled(*size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        self.image.adjustSize()
        if not view and k and 0 <= i < len(self.vals) and self.vals[i].get("box"):
            self.scroll.ensureVisible(
                (x + r) * size[0] // (2 * pic.width()),
                (y + b) * size[1] // (2 * pic.height()),
                120,
                80,
            )

    def transfer(self):
        j = self.choice.currentData()
        if j is None:
            return
        self.host.geometry_panel.choice.setCurrentIndex(j)
        self.host.dimension_panel.figure.setCurrentIndex(j)
        self.host.tabs.setCurrentWidget(self.host.dimension_panel)
