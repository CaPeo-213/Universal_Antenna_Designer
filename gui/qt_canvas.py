"""Keep the Qt owner alive during deferred Matplotlib rendering."""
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
