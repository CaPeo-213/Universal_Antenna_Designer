from gui.vi_qt import toolbar as _toolbar
from core.vi import vi as _vi, labels as _labels
from pathlib import Path

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from core.config import DEMO_DIR, VERSION

from .engine import export, read_ffs


class Viewer(QDialog):
    def __init__(self, parent, project=None):
        super().__init__(parent)
        self.setWindowTitle(_vi(f"UAD {VERSION} | Farfield • Gain & Efficiency"))
        self.resize(1130, 750)
        self.folder = Path(project).parent if project else Path.cwd()
        self.files = []
        self.results = []
        root = QVBoxLayout(self)
        bar = QHBoxLayout()
        root.addLayout(bar)

        def button(title, fn):
            item = QPushButton(_vi(title))
            item.setAutoDefault(False)
            item.clicked.connect(fn)
            bar.addWidget(item)
            return item

        button("Open FFS…", self.choose)
        self.reload = button("Reload", lambda: self.load(self.files))
        button("Demo", lambda: self.load([DEMO_DIR / "demo_gain.ffs"]))
        bar.addStretch()
        self.save = button("Export CSV…", self.write)
        self.source = QLabel()
        self.source.setWordWrap(True)
        root.addWidget(self.source)
        self.summary = QLabel()
        self.summary.setStyleSheet(
            "background:#142539;color:#9ce3fc;padding:10px;font-size:12pt;"
        )
        root.addWidget(self.summary)
        self.figure = Figure(facecolor="#142132", constrained_layout=True)
        self.canvas = FigureCanvasQTAgg(self.figure)
        root.addWidget(_toolbar(self.canvas, self))
        root.addWidget(self.canvas, 1)
        cols = [
            "GHz",
            "D (dBi)",
            "G (dBi)",
            "Realized (dBi)",
            "Rad. %",
            "Total %",
            "θ°",
            "φ°",
            "Prad W",
            "Pacc W",
            "Pstim W",
            "Δθ°",
            "Δφ°",
        ]
        self.table = QTableWidget(0, len(cols))
        self.table.setHorizontalHeaderLabels(_labels(cols))
        self.table.setMaximumHeight(155)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.currentCellChanged.connect(self.select)
        root.addWidget(self.table)
        self.note = QLabel()
        self.note.setWordWrap(True)
        root.addWidget(self.note)
        self.clear()
        if project:
            self.source.setText(
                _vi("CST project: "
                + str(project)
                + "  •  Select the matching exported .ffs file(s).")
            )

    def clear(self):
        self.results = []
        self.table.setRowCount(0)
        self.figure.clear()
        self.canvas.draw_idle()
        self.source.setText(
            _vi("Open full-sphere CST Farfield Source files from the same one-port simulation.")
        )
        self.summary.setText(_vi("One row per monitor frequency"))
        self.note.setText(
            _vi("S11 alone cannot provide radiation efficiency. Export Farfield Source (.ffs) in CST.")
        )
        self.save.setEnabled(False)
        self.reload.setEnabled(bool(self.files))

    def choose(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, _vi("CST farfield sources"), str(self.folder), _vi("Farfield Source (*.ffs)")
        )
        if files:
            self.load(files)

    def load(self, files):
        self.files = [Path(f) for f in files]
        self.clear()
        try:
            rows = []
            for path in self.files:
                rows.extend(read_ffs(path))
            rows.sort(key=lambda r: r.GHz)
            if len(set(r.GHz for r in rows)) != len(rows):
                raise ValueError(
                    "Duplicate frequencies. Select only one simulation and excitation."
                )
            self.results = rows
            self.source.setText(_vi("  •  ".join(p.name for p in self.files)))
            self.source.setToolTip(_vi("\n".join(map(str, self.files))))
            self.table.setRowCount(len(rows))
            for i, row in enumerate(rows):
                for j, v in enumerate(vars(row).values()):
                    self.table.setItem(i, j, QTableWidgetItem(f"{v:.7g}"))
            self.table.resizeColumnsToContents()
            self.table.setCurrentCell(0, 0)
            self.select(0)
            self.draw()
            self.save.setEnabled(True)
            coarse = any(max(r.Delta_theta_deg, r.Delta_phi_deg) > 5 for r in rows)
            self.note.setText(
                _vi((
                    "DEMO • Synthetic data. "
                    if any(p.name == "demo_gain.ffs" for p in self.files)
                    else ""
                )
                + ("Coarse angular grid. " if coarse else "")
                + "Peaks sampled on the FFS grid. Angles use local axes. Lines connect monitor samples only.")
            )
        except Exception as e:
            self.clear()
            self.note.setText(_vi(f"Cannot load {path.name}: {e}"))

    def select(self, i, *args):
        if 0 <= i < len(self.results):
            r = self.results[i]
            self.summary.setText(
                _vi(f"{r.GHz:g} GHz    |    Gain {r.Gain_peak_dBi:.3f} dBi    |    Realized {r.Realized_peak_dBi:.3f} dBi    |    Radiation {r.Radiation_pct:.2f}%    |    Total {r.Total_pct:.2f}%")
            )

    def draw(self):
        a, b = self.figure.subplots(2, 1, sharex=True)
        x = [r.GHz for r in self.results]
        for ax, ylabel, lines in [
            (
                a,
                "Peak (dBi)",
                [
                    ("Directivity", "D_peak_dBi"),
                    ("Gain", "Gain_peak_dBi"),
                    ("Realized gain", "Realized_peak_dBi"),
                ],
            ),
            (
                b,
                "Efficiency (%)",
                [("Radiation", "Radiation_pct"), ("Total", "Total_pct")],
            ),
        ]:
            ax.set_facecolor("#142132")
            ax.set_ylabel(_vi(ylabel), color="white")
            ax.tick_params(colors="white")
            ax.grid(alpha=0.16)
            ax.ticklabel_format(useOffset=False, axis="x")
            for (label, key), color in zip(lines, ["#63cfff", "#f9bd62", "#70e0aa"]):
                ax.plot(
                    x,
                    [getattr(r, key) for r in self.results],
                    "o-",
                    color=color,
                    label=_vi(label),
                )
            ax.legend(
                loc="lower left",
                bbox_to_anchor=(0, 1),
                ncol=len(lines),
                frameon=False,
                labelcolor="white",
                fontsize=9,
            )
        b.set_ylim(-2, 105)
        b.set_xlabel(_vi("Monitor frequency (GHz)"), color="white")
        if len(x) == 1:
            b.set_xticks(x)
        self.canvas.draw_idle()

    def write(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            _vi("New summary"),
            str(self.folder / "farfield_summary.csv"),
            _vi("CSV (*.csv)"),
        )
        if path:
            try:
                export(Path(path).with_suffix(".csv"), self.results)
            except Exception as exc:
                QMessageBox.warning(self, _vi("Choose a new, writable filename"), _vi(str(exc)))
