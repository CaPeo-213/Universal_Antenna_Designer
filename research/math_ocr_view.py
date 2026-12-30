"""Visual review and optional re-reading of a PDF area."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QPen, QColor
from PySide6.QtWidgets import (
    QWidget,
    QDialog,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QSplitter,
)
from .recognition_view import grid, populate
from . import math_ocr as engine
from .database import digest
from .equations import UNITS, FORMS, solve


class Region(QDialog):
    def __init__(self, parent, host):
        super().__init__(parent)
        from matplotlib.figure import Figure
        from matplotlib.widgets import RectangleSelector
        from gui.qt_canvas import PreviewCanvas
        import pymupdf as pdf
        from .crop_view import raster

        self.setWindowTitle(_vi("Math OCR • Chọn vùng trên trang gốc"))
        self.resize(800, 720)
        self.num = host.page.value()
        self.result = []
        self.host = host
        if digest(host.path) != host.data["sha256"]:
            raise ValueError("Mở lại PDF đã thay đổi.")
        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(
                _vi(f"Trang {self.num}  •  Kéo khung quanh một công thức hoặc vùng bản vẽ. Cuộn chuột để phóng to.")
            )
        )
        fig = Figure()
        canvas = PreviewCanvas(fig)
        layout.addWidget(canvas, 1)
        with pdf.open(str(host.path)) as doc:
            page = doc[self.num - 1]
            page.set_rotation(0)
            w, h = page.rect.width, page.rect.height
            image = raster(page, [0, 0, w, h], 3800)
        ax = fig.add_axes([0, 0, 1, 1])
        ax.imshow(image, extent=(0, w, h, 0))
        ax.axis("off")
        self.selector = RectangleSelector(
            ax, lambda *_: None, button=[1], interactive=True
        )

        def zoom(e):
            if e.inaxes != ax:
                return
            factor = 0.8 if e.step > 0 else 1.25
            for fn, lim, c in [
                (ax.set_xlim, ax.get_xlim(), e.xdata),
                (ax.set_ylim, ax.get_ylim(), e.ydata),
            ]:
                fn(*[c + (a - c) * factor for a in lim])
            canvas.draw_idle()

        canvas.mpl_connect("scroll_event", zoom)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.kind = _VN_QComboBox()
        self.kind.addItems(
            [
                "Công thức",
                "Số đo trên bản vẽ",
                "Một số đo ngang",
                "Một số đo dọc ↶",
                "Một số đo dọc ↷",
            ]
        )
        bar.addWidget(self.kind)
        read = QPushButton(_vi("Đọc vùng chọn"))
        read.clicked.connect(self.read)
        bar.addWidget(read)

    def read(self):
        import pymupdf as pdf
        from .crop_view import raster
        from uuid import uuid4
        from PIL import Image

        try:
            l, r, t, b = map(float, self.selector.extents)
            with pdf.open(str(self.host.path)) as doc:
                page = doc[self.num - 1]
                page.set_rotation(0)
                box = list(pdf.Rect(l, t, r, b) & page.rect)
                if self.kind.currentIndex():
                    from .paired_layers import inside

                    self.result = inside(
                        self.host.data["math_ocr"]["items"], self.num, box
                    )
                    if self.result:
                        self.accept()
                        return
                im = raster(page, box, 2000)
            idx = self.kind.currentIndex()
            name = "roi_" + uuid4().hex + ".png"
            if idx >= 2:
                if idx >= 3:
                    im = im.transpose(
                        Image.Transpose.ROTATE_90
                        if idx == 3
                        else Image.Transpose.ROTATE_270
                    )
                raw = "".join(v[0] for v in engine.words(im, 7, True))
                if not engine.number(raw):
                    raw = ""
                self.result = [
                    dict(
                        kind="number",
                        page=self.num,
                        raw=raw,
                        expression="",
                        alternatives=[],
                        image=name,
                        figure=None,
                        size=list(im.size),
                        box=[0, 0, *im.size],
                        pdf_box=box,
                        method="Vùng chọn",
                    )
                ]
            else:
                self.result = engine.scan(
                    im, box, self.num, name, ["formula", "drawing"][idx]
                )
                if not self.result and not idx:
                    self.result = [
                        dict(
                            kind="formula",
                            page=self.num,
                            raw="",
                            expression="",
                            alternatives=[],
                            image=name,
                            figure=None,
                            size=list(im.size),
                            box=[0, 0, *im.size],
                            pdf_box=box,
                            method="Nhập tay",
                        )
                    ]
            if not self.result:
                raise ValueError(
                    "Không nhận ra nhãn. Chọn một số đo ngang hoặc dọc để nhập tay. Thử chọn nhãn có đơn vị hoặc kiểm tra Tesseract."
                )
            im.save(self.host.out / name)
            self.accept()
        except Exception as exc:
            QMessageBox.warning(self, _vi("Math OCR"), _vi(str(exc)))


class MathView(QWidget):
    def __init__(self, host):
        super().__init__()
        self.host = host
        self.current = None
        layout = QVBoxLayout(self)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        bar.addWidget(self.summary, 1)
        button = QPushButton(_vi("Khoanh vùng trang hiện tại…"))
        button.clicked.connect(self.region)
        bar.addWidget(button)
        split = QSplitter()
        layout.addWidget(split, 1)
        self.table = grid(["Trang", "Loại", "Đề xuất OCR", "Kiểm tra"])
        split.addWidget(self.table)
        pane = QWidget()
        side = QVBoxLayout(pane)
        split.addWidget(pane)
        split.setSizes([470, 510])
        self.source = QLabel()
        self.detail = QLabel()
        for v in [self.source, self.detail]:
            v.setAlignment(Qt.AlignCenter)
            v.setMinimumWidth(165)
            side.addWidget(v)
        self.note = QLabel()
        self.note.setWordWrap(True)
        self.note.setTextFormat(Qt.PlainText)
        side.addWidget(self.note)
        self.value = QLineEdit()
        self.unit = _VN_QComboBox()
        self.unit.addItems(["Chọn đơn vị", "mm", "cm", "mil", "μm"])
        row = QHBoxLayout()
        layout.addLayout(row)
        row.addWidget(self.value, 1)
        row.addWidget(self.unit)
        self.go = QPushButton(_vi("Xác nhận"))
        row.addWidget(self.go)
        self.go.clicked.connect(self.confirm)
        self.table.currentCellChanged.connect(self.pick)
        hint = QLabel(
            _vi("Kiểm tra dấu thập phân, chỉ số dưới và đơn vị. Chọn đúng hình trong Geometry trước khi chuyển số đo. Việc chuyển chưa áp dụng tỷ lệ.")
        )
        hint.setWordWrap(True)
        layout.addWidget(hint)

    def load(self):
        rep = self.host.data["math_ocr"]
        self.items = rep["items"]
        status = (
            f'{len(self.items)} vùng OCR  •  {len(rep["warnings"])} cảnh báo'
            if rep["available"]
            else f"OCR nội bộ • {len(self.items)} vùng. Chưa thấy Tesseract. Có thể đọc nhãn mm theo tương phản, công thức ảnh cần Tesseract."
        )
        self.summary.setText(_vi(status))
        rows = []
        for t in self.items:
            formula = t["kind"] == "formula"
            value = t.get("corrected") or t["expression"] or t["raw"]
            label = "Đã xác nhận" if t.get("corrected") else "Cần kiểm tra"
            if not formula and not t.get("corrected"):
                val = engine.number(t["raw"])
                if val and (val[0] >= 200 or len(t["alternatives"]) > 1):
                    label = "Kiểm tra dấu phẩy"
            if "estimate" in t and not t.get("corrected"):
                label = f'≈ {t["estimate"]:.6g} ' + UNITS.get(t["variable"], "mm")
            rows.append(
                [t["page"], "Công thức" if formula else "Số đo", value[:38], label]
            )
        populate(self.table, rows)
        self.pick(self.table.currentRow())

    def pick(self, i, *_):
        self.current = None
        self.go.setEnabled(False)
        if i < 0 or i >= len(self.items):
            return
        t = self.current = self.items[i]
        formula = t["kind"] == "formula"
        self.value.setText(t.get("corrected") or t["expression"] or t["raw"])
        self.unit.setVisible(not formula)
        self.unit.setCurrentIndex(0)
        parsed = engine.number(t["raw"])
        unit = t.get("unit") or (parsed[1] if parsed else "")
        if unit:
            self.unit.setCurrentText("μm" if unit in ("um", "µm") else unit)
        self.go.setText(
            _vi("Xác nhận → Equation Analysis" if formula else "Chuyển → Dimension Mapping")
        )
        self.go.setEnabled(True)
        pix = QPixmap(str(self.host.out / t["image"]))
        pix = pix.scaled(*t["size"], Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
        l, y, r, b = t["box"]
        crop = pix.copy(max(l - 4, 0), max(y - 4, 0), r - l + 8, b - y + 8)
        if not formula:
            pen = QPainter(pix)
            pen.setPen(QPen(QColor("#ff9400"), max(2, pix.width() // 240)))
            pen.drawRect(l - 4, y - 4, r - l + 8, b - y + 8)
            pen.end()
        self.source.setPixmap(
            pix.scaled(445, 245, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )
        self.detail.clear()
        if not formula or pix.height() > 260:
            self.detail.setPixmap(
                crop.scaled(420, 78, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )
        text = t["method"] + " • OCR gốc  " + t["raw"][:135]
        if len(t["alternatives"]) > 1:
            text += " • Các cách đọc  " + ", ".join(t["alternatives"])
        if t["expression"] in FORMS.values():
            text += " • Suy luận theo mẫu, cần đối chiếu ảnh."
        if t.get("error"):
            text += " • " + t["error"]
        self.note.setText(_vi(text))

    def region(self):
        try:
            dlg = Region(self, self.host)
            if dlg.exec():
                report = self.host.data["math_ocr"]
                engine.summarize(
                    {"items": dlg.result}, self.host.data["equation_analysis"]
                )
                if dlg.result and dlg.result[0].get("native"):
                    i = (
                        self.items.index(dlg.result[0])
                        if dlg.result[0] in self.items
                        else next(
                            (
                                k
                                for k, t in enumerate(self.items)
                                if t["pdf_box"] == dlg.result[0]["pdf_box"]
                            ),
                            0,
                        )
                    )
                    self.table.setCurrentCell(i, 0)
                    self.summary.setText(
                        _vi(f"Đã xác định {len(dlg.result)} nhãn trong vùng. "
                        + ", ".join(t["raw"] for t in dlg.result[:15]))
                    )
                    dlg.deleteLater()
                    return
                i = len(self.items)
                report["items"].extend(dlg.result)
                self.load()
                self.table.setCurrentCell(i, 0)
            dlg.deleteLater()
        except Exception as exc:
            QMessageBox.warning(self, _vi("OCR"), _vi(str(exc)))

    def confirm(self):
        t = self.current
        if t is None:
            return
        i = self.table.currentRow()
        value = self.value.text().strip()
        try:
            if t["kind"] == "formula":
                report = self.host.data["equation_analysis"]
                f, solution = engine.preview(report, t, value)
                if (
                    f["key"] in solution["errors"]
                    and "miền" in solution["errors"][f["key"]]
                ):
                    raise ValueError(solution["errors"][f["key"]])
                eq = self.host.eq_panel
                if eq.applied != eq.edit.text():
                    raise ValueError("Hãy bấm Tính lại trong Equation Analysis trước.")
                prior = [v for v in report["formulas"] if v["key"] == f["key"]]
                if prior:
                    if (
                        QMessageBox.question(
                            self,
                            _vi("Math OCR"),
                            _vi(f'Thay công thức hiện dùng cho {f["key"]}? Bản trước sẽ lưu trong equations.json.'),
                        )
                        != QMessageBox.Yes
                    ):
                        return
                    report.setdefault("replaced", []).extend(prior)
                report["formulas"] = [
                    v for v in report["formulas"] if v not in prior
                ] + [f]
                report["solution"] = solution
                eq.load(report, self.host.out)
                if f["key"] in eq.keys:
                    eq.table.setCurrentCell(eq.keys.index(f["key"]), 0)
                target = eq
            else:
                if not self.unit.currentIndex():
                    raise ValueError("Chọn đơn vị ghi trên bản vẽ.")
                mm = engine.to_mm(value, self.unit.currentText())
                target = self.host.dimension_panel
                if t.get("native"):
                    for j, g in enumerate(self.host.data["geometry"]["figures"]):
                        if g.get("stage", {}).get("image") == t["image"]:
                            target.figure.setCurrentIndex(j)
                            break
                if (
                    not target.item
                    or not target.item["parts"]
                    or target.item["page"] != t["page"]
                ):
                    raise ValueError(
                        f'Chọn hình đã phân vùng ở trang {t["page"]} trong Geometry trước.'
                    )
                target.reference.setCurrentIndex(0)
                target.mm.setText(_vi(f"{mm:.12g}"))
                t.update(
                    unit=self.unit.currentText(), mm=mm, target=target.item["source"]
                )
            t["corrected"] = value
            if t["kind"] == "number" and hasattr(self.host, "auto_panel"):
                self.host.auto_panel.refresh()
                target.mm.setText(_vi(f"{mm:.12g}"))
            self.table.item(i, 2).setText(value)
            self.table.item(i, 3).setText("Đã xác nhận")
            self.host.tabs.setCurrentWidget(target)
        except (ValueError, ArithmeticError) as exc:
            QMessageBox.warning(self, _vi("Math OCR"), _vi(str(exc)))
