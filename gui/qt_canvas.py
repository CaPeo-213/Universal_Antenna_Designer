"""Keep the Qt owner alive during deferred Matplotlib rendering."""
from core.vi import vi as _vi

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from shiboken6 import isValid


class PreviewCanvas(FigureCanvasQTAgg):
    def draw(self):
        if not isValid(self):
            return
        # A detached library tab may otherwise be collected during layout.
        owner = self.window()
        try:
            return super().draw()
        except RuntimeError:
            if isValid(owner) and isValid(self):
                raise

    def _draw_idle(self):
        if isValid(self):
            return super()._draw_idle()

    def enable_pointer_zoom(self):
        """Zoom the projected plane, so even perspective views keep the picked pixel."""
        if hasattr(self, "_pan_anchor"):
            return
        self._pan_anchor = None
        self.setToolTip(
            _vi("Lăn chuột để zoom tại con trỏ • Kéo nút giữa để dịch • Nhấp đúp nút giữa để đặt lại")
        )
        self.mpl_connect("draw_event", self._init_navigation)
        self.mpl_connect("scroll_event", self._wheel)
        self.mpl_connect("button_press_event", self._begin_pan)
        self.mpl_connect("motion_notify_event", self._drag_pan)
        self.mpl_connect("button_release_event", self._end_pan)

    def _init_navigation(self, event):
        for a in self.figure.axes:
            if a.name == "3d" and not hasattr(a, "_uad_pan"):
                a.mouse_init(pan_btn=[])
                a._uad_pan = True

    def _wheel(self, e):
        import numpy as np

        a = e.inaxes
        if a is None or a.name not in ("rectilinear", "3d") or not e.step:
            return
        box = a.viewLim.get_points().copy()
        if not hasattr(a, "_uad_home"):
            a._uad_home = box.copy()
        anchor = np.array([e.xdata, e.ydata], dtype=float)
        if not np.isfinite(anchor).all():
            return
        scale = 1.22 ** (-max(-6, min(6, e.step)))
        home = a._uad_home
        relative = abs((box[1, 0] - box[0, 0]) / (home[1, 0] - home[0, 0]))
        if not 1e-4 <= relative * scale <= 20:
            return
        self._viewport(a, anchor + (box - anchor) * scale)

    def _viewport(self, a, box):
        # Automatic margin changes would move the item away from the pointer.
        if self.figure.get_constrained_layout():
            self.figure.set_layout_engine("none")
        if a.name == "3d":
            a.viewLim.set_points(box)
            a.stale = True
        else:
            a.set_xlim(*box[:, 0])
            a.set_ylim(*box[:, 1])
        self.draw_idle()

    def _begin_pan(self, e):
        a = e.inaxes
        if e.button != 2 or a is None or a.name not in ("rectilinear", "3d"):
            return
        if not hasattr(a, "_uad_home"):
            a._uad_home = a.viewLim.get_points().copy()
        if e.dblclick:
            self._viewport(a, a._uad_home.copy())
            self._pan_anchor = None
        else:
            self._pan_anchor = (a, e.x, e.y, a.viewLim.get_points().copy())

    def _drag_pan(self, e):
        if self._pan_anchor:
            a, x, y, box = self._pan_anchor
            delta = (box[1] - box[0]) * [
                (x - e.x) / a.bbox.width,
                (y - e.y) / a.bbox.height,
            ]
            self._viewport(a, box + delta)

    def _end_pan(self, e):
        self._pan_anchor = None
