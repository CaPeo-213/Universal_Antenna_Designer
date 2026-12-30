"""Select a planar region from the original page and review its indexed mask."""
from core.vi import vi as _vi

from pathlib import Path
import numpy as np
from PIL import Image
from matplotlib.figure import Figure
from matplotlib.widgets import RectangleSelector
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QSpinBox,
    QCheckBox,
    QMessageBox,
)
from gui.qt_canvas import PreviewCanvas
from .geometry import analyze_figure
from .pdf_panels import metal_color, segment
from .dimension_mapping import calibrate
from .database import digest


def raster(page, box, limit):
    import pymupdf as pdf

    rect = pdf.Rect(box) & page.rect
    if min(rect.width, rect.height) < 5:
        raise ValueError("Vùng chọn quá nhỏ.")
    scale = min(12, limit / max(rect.width, rect.height))
    pix = page.get_pixmap(
        matrix=pdf.Matrix(scale, scale), clip=rect, alpha=False, annots=False
    )
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def append_crop(data, out, num, box, image, options):
    from .extract import caption

    page = data["pages"][num - 1]
    index = len(page["figures"]) + 1
    name = f"p{num:04d}_figure_{index:02d}.png"
    caps = [x for x in page["captions"] if x["kind"] == "figure"]
    fig = dict(
        png=name,
        method="manual",
        category="Geometry",
        bbox=box,
        caption=caption(box, caps) or caption(box, caps, True),
        **options,
    )
    image.save(Path(out) / name)
    record = analyze_figure(fig, num, index, out)
    if not record["mask"]:
        raise ValueError(" • ".join(record["notes"]))
    scale = calibrate(record, [])
    page["figures"].append(fig)
    data["geometry"]["figures"].append(record)
    data["dimensions"]["figures"].append(scale)


class CropDialog(QDialog):
    def __init__(self, parent, path, data, out, num, initial=None):
        super().__init__(parent)
        if digest(path) != data["sha256"]:
            raise ValueError("PDF đã thay đổi. Hãy trích xuất lại.")
        self.path, self.data, self.out, self.num = path, data, out, num
        self.image = None
        self.setWindowTitle(_vi(f"UAD • Chọn vùng anten • Trang {num}"))
        self.resize(1140, 660)
        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(
                _vi("1   Kéo khung quanh một mặt anten trên trang bên trái.     2   Bấm màu kim loại trên hình giữa.     3   Kiểm tra mặt nạ bên phải.")
            )
        )
        fig = Figure()
        self.canvas = PreviewCanvas(fig)
        layout.addWidget(self.canvas, 1)
        self.full, self.src, self.mask = fig.subplots(1, 3)
        fig.subplots_adjust(left=0.01, right=0.99, bottom=0.04, top=0.91, wspace=0.05)
        for a in (self.full, self.src, self.mask):
            a.axis("off")
        w, h = data["pages"][num - 1]["size_pt"]
        self.full.imshow(self.read([0, 0, w, h], 1500), extent=(0, w, h, 0))
        self.full.set_title(_vi("Trang PDF"))
        self.selector = RectangleSelector(
            self.full,
            self.select,
            button=[1],
            minspanx=5,
            minspany=5,
            interactive=True,
            useblit=False,
        )
        self.canvas.mpl_connect("button_press_event", self.pick)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        bar.addWidget(QLabel(_vi("Dung sai RGB")))
        self.tol = QSpinBox()
        self.tol.setRange(1, 180)
        self.tol.setValue(34)
        bar.addWidget(self.tol)
        self.tol.valueChanged.connect(self.render)
        self.board = QCheckBox(_vi("Khung là bo mạch"))
        self.bottom = QCheckBox(_vi("Mặt dưới"))
        self.clean = QCheckBox(_vi("Nối nét đứt ≤ 4 px"))
        for c in [self.board, self.bottom, self.clean]:
            bar.addWidget(c)
            c.toggled.connect(self.render)
        bar.addStretch()
        self.save = QPushButton(_vi("Thêm vào Geometry"))
        self.save.setEnabled(False)
        self.save.clicked.connect(self.commit)
        bar.addWidget(self.save)
        self.note = QLabel(_vi("Chọn vùng từ bản vẽ phẳng. Không nối nét khi có khe hẹp."))
        layout.addWidget(self.note)
        if initial:
            l, t, r, b = initial
            self.selector.extents = l, r, t, b
            self.load(initial)

    def read(self, box, size):
        import pymupdf as pdf

        with pdf.open(str(self.path)) as doc:
            page = doc[self.num - 1]
            page.set_rotation(0)
            return raster(page, box, size)

    def select(self, start, end):
        x, r, y, b = self.selector.extents
        self.load([x, y, r, b])

    def load(self, box):
        self.box = list(map(float, box))
        self.save.setEnabled(False)
        self.image = None
        try:
            self.image = self.read(box, 790)
            self.src.clear()
            self.src.axis("off")
            self.src.imshow(self.image)
            self.src.set_title(_vi("Chọn màu ở đây"))
            try:
                self.color = metal_color(self.image)
            except (ValueError, IndexError):
                self.color = [0, 0, 0]
            self.render()
        except Exception as e:
            self.note.setText(_vi(str(e)))

    def pick(self, event):
        if event.inaxes == self.src and self.image is not None and event.button == 1:
            x, y = round(event.xdata), round(event.ydata)
            if 0 <= x < self.image.width and 0 <= y < self.image.height:
                self.color = list(self.image.getpixel((x, y)))
                self.render()

    def render(self, *_):
        if self.image is None:
            return
        self.mask.clear()
        self.mask.axis("off")
        self.save.setEnabled(False)
        try:
            self.options = dict(
                color=self.color,
                tol=self.tol.value(),
                side="bottom" if self.bottom.isChecked() else "top",
                board=self.board.isChecked(),
                cleanup=self.clean.isChecked(),
            )
            title, parts, m, _ = segment(
                self.image,
                self.color,
                self.tol.value(),
                self.bottom.isChecked(),
                self.board.isChecked(),
                self.clean.isChecked(),
            )
            ink = np.isin(
                m, [i for i, p in enumerate(parts, 1) if p[0] not in ("Board", "Slot")]
            )
            self.mask.imshow(ink, cmap="Blues", vmin=0, vmax=1, interpolation="nearest")
            self.mask.set_title(_vi("Xanh đậm = kim loại"))
            self.note.setText(
                _vi(f"RGB {self.color}   •   {title}   •   Cần hiệu chuẩn lại theo kích thước thật.")
            )
            self.save.setEnabled(True)
        except ValueError as exc:
            self.note.setText(_vi(str(exc)))
        self.canvas.draw_idle()

    def commit(self):
        try:
            if digest(self.path) != self.data["sha256"]:
                raise ValueError("PDF đã thay đổi.")
            append_crop(
                self.data, self.out, self.num, self.box, self.image, self.options
            )
            self.accept()
        except Exception as exc:
            QMessageBox.warning(self, _vi("PDF"), _vi(str(exc)))
