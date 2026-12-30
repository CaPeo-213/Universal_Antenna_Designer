from gui.vi_qt import toolbar as _toolbar
"""Launch optimization from an editor or a saved design."""
from core.vi import vi as _vi

from gui.qt_canvas import PreviewCanvas

from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
)
from designs.automatic import Requirements
from designs.design_manager import DesignManager


def targets(seed):
    p = seed["parameters"]
    f = p["frequency_ghz"]
    return Requirements(
        frequency_ghz=f,
        bandwidth_mhz=min(100.0, f * 100),
        conductor=p.get("material", p.get("conductor", "PEC")),
        substrate=(
            p.get("substrate", seed["material_name"]) if "epsilon_r" in p else "FR4"
        ),
        epsilon_r=p.get("epsilon_r", 4.3),
        tan_delta=p.get("tan_delta", 0.02),
        substrate_height_mm=p.get("substrate_height_mm", 1.6),
        copper_thickness_mm=p.get("copper_thickness_mm", 0.035),
    )


def launch(parent, seed, root):
    from gui.optimizer import Optimizer

    try:
        if seed["antenna_type"] == "pdf_planar":
            picker = FeedPicker(parent, seed["parameters"])
            try:
                if not picker.exec():
                    return
                seed = picker.record
            finally:
                picker.deleteLater()
        dialog = Optimizer(parent, seed, targets(seed), root)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()
    except Exception as exc:
        QMessageBox.warning(parent, _vi("Optimize in CST"), _vi(str(exc)))


class FeedPicker(QDialog):
    def __init__(self, parent, params):
        super().__init__(parent)
        from matplotlib.backends.backend_qtagg import (
            NavigationToolbar2QT,
        )
        from research.reconstruction_export import render
        from research.pdf_port import labels

        self.setWindowTitle(_vi("UAD • Xác nhận cổng rời trước khi tối ưu"))
        self.resize(850, 660)
        self.params = dict(params)
        self.points = self.params.pop("feed_px", [])
        self.mask = labels(params)
        self.expected = 1 if params["full_ground"] or params.get("back_tiles_px") else 2
        layout = QVBoxLayout(self)
        prompt = (
            "Chọn điểm cấp trên kim loại. Cổng nối thẳng xuống mặt đất phía sau."
            if self.expected == 1
            else "Chọn hai vùng kim loại tách rời ở hai bên khe theo X hoặc Y. Cổng sẽ bám hai mép khe."
        )
        if self.expected == 2 and self.mask.max() < 2:
            prompt = "Chỉ có một vùng dẫn. Nếu thiết kế có mặt đất phía sau, bật Add full metal ground trong Reconstruction rồi cập nhật hình."
        hint = QLabel(_vi(prompt + " Lăn chuột tại điểm cần phóng to, sau đó nhấp trái để chọn."))
        hint.setWordWrap(True)
        layout.addWidget(hint)
        self.canvas = PreviewCanvas(render(params))
        self.canvas.enable_pointer_zoom()
        self.toolbar = _toolbar(self.canvas, self)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas, 1)
        self.ax = self.canvas.figure.axes[0]
        (self.line,) = self.ax.plot([], [], "o-", color="#e63733", lw=2, markersize=7)
        self.canvas.mpl_connect("button_press_event", self.click)
        self.note = QLabel()
        self.note.setWordWrap(True)
        layout.addWidget(self.note)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        clear = QPushButton(_vi("Chọn lại"))
        clear.clicked.connect(self.reset)
        self.ok = QPushButton(_vi("Xác nhận cổng và mở tối ưu"))
        self.ok.clicked.connect(self.accept)
        bar.addWidget(clear)
        bar.addWidget(self.ok)
        self.redraw()

    def reset(self):
        self.points = []
        self.redraw()

    def click(self, event):
        from research.pdf_port import contact, pixel

        if event.button != 1 or event.inaxes is not self.ax or self.toolbar.mode:
            return
        if len(self.points) >= self.expected:
            self.reset()
        point = pixel(self.params, event.xdata, event.ydata)
        try:
            contact(self.mask, point)
        except ValueError as exc:
            self.note.setText(_vi(str(exc)))
            return
        self.points = self.points + [point]
        self.redraw()

    def redraw(self):
        from research.pdf_port import xy
        from research.reconstruction import design

        self.record = None
        self.ok.setEnabled(False)
        points = [xy(self.params, x + 0.5, y + 0.5) for x, y in self.points]
        self.note.setText(_vi(f"Điểm đã chọn {len(points)}/{self.expected}"))
        if len(points) == self.expected:
            try:
                self.record = design(dict(self.params, feed_px=self.points))
                a, b = self.record["calculated_dimensions"]["pdf_port"]
                self.note.setText(
                    _vi(f"P1 {a} → P2 {b} mm • Kiểm tra vị trí đánh dấu đỏ trước khi xác nhận.")
                )
                points = [a[:2], b[:2]]
                self.ok.setEnabled(True)
            except ValueError as exc:
                self.note.setText(_vi(str(exc)))
        self.line.set_data([p[0] for p in points], [p[1] for p in points])
        self.canvas.draw_idle()
