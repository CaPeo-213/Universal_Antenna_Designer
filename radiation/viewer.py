from gui.vi_qt import toolbar as _toolbar
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox
from pathlib import Path

import numpy as np
from matplotlib import cm, colors
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from core.config import DEMO_DIR, VERSION

from .pattern import beam, db, export, read_ffs

BG = "#111e2d"
FG = "#e0ebf4"
COLORS = ("#49d7e2", "#ffb961")


class PatternViewer(QDialog):
    def __init__(self, parent=None, project=None):
        super().__init__(parent)
        self.setWindowTitle(_vi(f"UAD {VERSION} | Radiation Pattern"))
        self.resize(1120, 805)
        self.folder = Path(project).parent if project else Path.cwd()
        self.data = []
        layout = QVBoxLayout(self)
        row = QHBoxLayout()
        layout.addLayout(row)

        def button(label, slot):
            b = QPushButton(_vi(label))
            b.setAutoDefault(False)
            b.clicked.connect(slot)
            row.addWidget(b)
            return b

        button("Open FFS…", self.choose)
        button("Demo", lambda: self.load([DEMO_DIR / "demo_pattern.ffs"]))
        self.freq = _VN_QComboBox()
        self.freq.setMinimumWidth(120)
        row.addWidget(self.freq)
        row.addStretch()
        self.view = _VN_QComboBox()
        self.view.addItems(["2D Polar", "3D Surface"])
        row.addWidget(self.view)
        self.output = button("Export cuts CSV…", self.write)
        self.source = QLabel()
        self.source.setWordWrap(True)
        layout.addWidget(self.source)
        row = QHBoxLayout()
        layout.addLayout(row)
        row.addWidget(QLabel(_vi("Plane A • φ")))
        self.phi = QDoubleSpinBox()
        self.phi.setRange(0, 359.99)
        self.phi.setKeyboardTracking(False)
        self.phi.setSuffix("°")
        row.addWidget(self.phi)
        self.labels = _VN_QComboBox()
        self.labels.addItems(["A / B", "A = E, B = H", "A = H, B = E"])
        row.addWidget(self.labels)
        row.addStretch()
        row.addWidget(QLabel(_vi("Display floor")))
        self.floor = _VN_QComboBox()
        self.floor.addItems(["−20 dB", "−30 dB", "−40 dB", "−60 dB"])
        self.floor.setCurrentIndex(1)
        row.addWidget(self.floor)
        self.linear = QCheckBox(_vi("3D radius = linear power"))
        row.addWidget(self.linear)
        self.summary = QLabel()
        self.summary.setStyleSheet(
            "background:#172c41;color:#c0eeff;padding:9px;font-size:11pt;"
        )
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        self.fig = Figure(facecolor=BG, constrained_layout=True)
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.nav = _toolbar(self.canvas, self)
        layout.addWidget(self.nav)
        layout.addWidget(self.canvas, 1)
        self.status = QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        for box in (self.view, self.freq, self.floor, self.labels):
            box.currentIndexChanged.connect(self.draw)
        self.linear.toggled.connect(self.draw)
        self.phi.valueChanged.connect(self.draw)
        self.clear()

    def clear(self):
        self.data = []
        self.freq.clear()
        self.output.setEnabled(False)
        self.fig.clear()
        self.canvas.draw_idle()
        self.source.setText(_vi("Open full-sphere FFS 3.0 or click Demo."))
        self.summary.setText(_vi("Relative total power • 0 dB = global peak"))
        self.status.setText(
            _vi("Use Open FFS for the original fields, not the summary CSV.")
        )
        self.nav.update()

    def choose(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, _vi("Farfield sources"), str(self.folder), _vi("Farfield Source (*.ffs)")
        )
        if files:
            self.folder = Path(files[0]).parent
            self.load(files)

    def load(self, files):
        self.clear()
        try:
            rows = sorted(
                [(p, Path(f)) for f in files for p in read_ffs(f)],
                key=lambda pair: pair[0].GHz,
            )
            if not rows or len(set(p.GHz for p, f in rows)) != len(rows):
                raise ValueError("Select distinct monitor frequencies.")
            self.data = rows
            self.freq.blockSignals(True)
            self.freq.addItems([f"{p.GHz:.10g} GHz" for p, f in rows])
            self.freq.blockSignals(False)
            self.draw()
            self.output.setEnabled(True)
        except Exception as exc:
            self.freq.blockSignals(False)
            self.clear()
            self.status.setText(_vi(f"Could not open data: {exc}"))

    def draw(self, *_):
        if not self.data or self.freq.currentIndex() < 0:
            return
        p, path = self.data[self.freq.currentIndex()]
        s = p.summary
        phi = self.phi.value()
        floor = [20, 30, 40, 60][self.floor.currentIndex()]
        three = self.view.currentIndex() == 1
        self.linear.setEnabled(three)
        demo = "SYNTHETIC   •   " if path.name.startswith("demo_") else ""
        self.source.setText(
            _vi(f"{demo}{path.name}    |    Δθ {s.Delta_theta_deg:g}°   Δφ {s.Delta_phi_deg:g}°    |    Local FFS axes")
        )
        self.source.setToolTip(_vi(str(path)))
        ph = "undefined at pole" if s.Theta_deg in (0, 180) else f"{s.Phi_deg % 360:g}°"
        self.summary.setText(
            _vi(f"Peak θ {s.Theta_deg:g}°   φ {ph}    |    D {s.D_peak_dBi:.3f} dBi    |    Gain {s.Gain_peak_dBi:.3f} dBi    |    Realized {s.Realized_peak_dBi:.3f} dBi")
        )
        self.fig.clear()
        self.nav.update()
        if three:
            self.surface(p, floor)
        else:
            ax = self.fig.add_subplot(111, projection="polar", facecolor=BG)
            ax.set_theta_zero_location("N")
            ax.set_theta_direction(-1)
            ax.set_ylim(0, floor)
            ticks = np.linspace(0, floor, 5)
            ax.set_yticks(ticks[1:], labels=[f"{t - floor:g}" for t in ticks[1:]])
            ax.set_rlabel_position(28)
            ax.tick_params(colors=FG, labelsize=9)
            ax.spines["polar"].set_color("#6e8598")
            ax.grid(alpha=0.24)
            ax.set_title(
                _vi(f"{p.GHz:g} GHz   •   Relative power (dB)   •   0° = +Z"),
                color=FG,
                pad=16,
            )
        descriptions = []
        for i, label in enumerate(
            [("A", "B"), ("E", "H"), ("H", "E")][self.labels.currentIndex()]
        ):
            angle = (phi + i * 90) % 360
            plane = {0: "XZ", 90: "YZ"}.get(angle % 180, "")
            u = p.cut(angle)
            peak, l, r = beam(u)
            name = f"{label}  {plane}  φ={angle:g}°"
            width = "N/A" if l is None else f"{l + r:.2f}°"
            descriptions.append(
                f"{name}    HPBW {width}    cut peak "
                + ("N/A" if peak is None else f"{peak:g}° ({db(u.max()):.2f} dB)")
            )
            if not three:
                deg = np.linspace(0, 360, len(u) + 1)
                radius = np.maximum(0, db(np.r_[u, u[0]]) + floor)
                ax.plot(
                    np.deg2rad(deg),
                    radius,
                    color=COLORS[i],
                    lw=2,
                    label=_vi(name),
                    ls="--" if i else "-",
                )
                if l is not None:
                    height = floor + db(u.max() / 2)
                    if height > 0:
                        ax.scatter(
                            np.deg2rad([peak - l, peak + r]),
                            [height] * 2,
                            color=COLORS[i],
                            s=35,
                            zorder=6,
                        )
        if not three:
            ax.legend(
                loc="upper left", bbox_to_anchor=(1.08, 1), labelcolor=FG, frameon=False
            )
        self.status.setText(
            _vi("\n".join(descriptions)
            + "\nHPBW uses half of each cut peak. First maximum on ties. N/A = no bounded lobe.")
        )
        self.canvas.draw_idle()

    def surface(self, p, floor):
        ax = self.fig.add_subplot(
            111, projection="3d", facecolor=BG, computed_zorder=False
        )
        x, y, z, u = p.mesh()
        norm = colors.Normalize(-floor, 0, clip=True)
        cmap = cm.viridis
        values = np.maximum(db(u), -floor)
        radius = u if self.linear.isChecked() else norm(values)
        # Decimate rendering only, retaining sampled peak, seam and poles.
        peak = np.unravel_index(u.argmax(), u.shape)

        def keep(n, i):
            return np.unique(np.r_[np.linspace(0, n - 1, min(n, 121)).astype(int), i])

        idx = np.ix_(keep(u.shape[0], peak[0]), keep(u.shape[1], peak[1]))
        ax.plot_surface(
            *[coord[idx] * radius[idx] for coord in (x, y, z)],
            facecolors=cmap(norm(values[idx])),
            rstride=1,
            cstride=1,
            shade=False,
            linewidth=0,
            antialiased=False,
        )
        ax.scatter(
            [x[peak]],
            [y[peak]],
            [z[peak]],
            color="#ff583a",
            edgecolors="white",
            s=65,
            zorder=10,
        )
        ax.set_box_aspect((1, 1, 1))
        for axis, letter in zip((ax.xaxis, ax.yaxis, ax.zaxis), "XYZ"):
            axis.set_label_text(letter, color=FG)
            axis.pane.set_facecolor(BG)
            axis.set_ticks([-1, 0, 1])
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.tick_params(colors=FG)
        ax.view_init(25, -55)
        ax.set_title(
            _vi(f"{p.GHz:g} GHz   •   Radius: "
            + ("linear power" if self.linear.isChecked() else "scaled dB")
            + "   •   Red: peak overlay"),
            color=FG,
        )
        cb = self.fig.colorbar(
            cm.ScalarMappable(norm=norm, cmap=cmap), ax=ax, shrink=0.7, pad=0.07
        )
        cb.ax.tick_params(colors=FG)
        cb.set_label(_vi("Relative power (dB)"), color=FG)

    def write(self):
        p, path = self.data[self.freq.currentIndex()]
        dest, _ = QFileDialog.getSaveFileName(
            self,
            _vi("New cuts file"),
            str(self.folder / f"{path.stem}_{p.GHz:g}GHz_cuts.csv"),
            _vi("CSV (*.csv)"),
        )
        if dest:
            try:
                export(Path(dest).with_suffix(".csv"), p, self.phi.value())
            except Exception as exc:
                QMessageBox.warning(self, _vi("Select a new filename"), _vi(str(exc)))
