from gui.vi_qt import toolbar as _toolbar
from core.vi import vi as _vi, labels as _labels
from gui.vi_qt import Choice as _VN_QComboBox
import math
from pathlib import Path

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QFileDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from core.config import VERSION

from .data import UNITS, bands, export, read_csv, read_project


def fmt(v):
    if math.isnan(v):
        return "N/A"
    if math.isinf(v):
        return "∞" if v > 0 else "−∞"
    return f"{v:.7g}"


class Viewer(QDialog):
    def __init__(self, parent, active=None):
        super().__init__(parent)
        self.setWindowTitle(_vi(f"UAD {VERSION} • Result Viewer"))
        self.resize(1060, 780)
        self.active = active
        self.folder = Path(getattr(parent, "project_dir", Path.cwd()))
        self.path = None
        self.pts = []
        main = QVBoxLayout(self)
        bar = QHBoxLayout()
        main.addLayout(bar)

        def button(text, slot):
            b = QPushButton(_vi(text))
            b.setAutoDefault(False)
            b.clicked.connect(slot)
            bar.addWidget(b)
            return b

        button("Active project", lambda: self.load(self.active)).setEnabled(
            bool(active)
        )
        button("Open CST / CSV…", self.choose)
        self.reload = button("Reload", lambda: self.load(self.path))
        bar.addStretch()
        bar.addWidget(QLabel(_vi("CST x unit")))
        self.unit = _VN_QComboBox()
        self.unit.addItems(list(UNITS))
        self.unit.currentTextChanged.connect(self.change_unit)
        bar.addWidget(self.unit)
        self.save = button("Export CSV…", self.write)
        self.source = QLabel()
        self.source.setWordWrap(True)
        main.addWidget(self.source)
        self.summary = QLabel()
        self.summary.setStyleSheet(
            "font-size: 12pt; font-weight: bold; color: #8dd9ff; background: #141f2d; padding: 6px"
        )
        self.summary.setWordWrap(True)
        main.addWidget(self.summary)
        self.figure = Figure(facecolor="#141f2d", constrained_layout=True)
        self.canvas = FigureCanvasQTAgg(self.figure)
        main.addWidget(_toolbar(self.canvas, self))
        main.addWidget(self.canvas, 1)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            _labels([
                "Low (GHz)",
                "High (GHz)",
                "BW −10 dB (MHz)",
                "Min at (GHz)",
                "S11 min (dB)",
            ])
        )
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setMaximumHeight(135)
        main.addWidget(self.table)
        self.note = QLabel()
        self.note.setWordWrap(True)
        main.addWidget(self.note)
        self.clear()
        if active:
            self.load(active)

    def clear(self):
        self.pts = []
        self.save.setEnabled(False)
        self.reload.setEnabled(bool(self.path))
        self.table.setRowCount(0)
        self.figure.clear()
        self.canvas.draw_idle()
        self.summary.clear()
        self.note.clear()
        self.source.setText(_vi("Choose a saved CST project or UAD CSV."))

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(
            self, _vi("Open results"), str(self.folder), _vi("Results (*.cst *.csv)")
        )
        if path:
            self.load(path)

    def change_unit(self, *_):
        if self.path and self.path.suffix.lower() == ".cst":
            self.load(self.path)

    def load(self, path):
        if not path:
            return
        self.path = Path(path)
        self.clear()
        self.folder = self.path.parent
        csv_mode = self.path.suffix.lower() == ".csv"
        self.unit.setEnabled(not csv_mode)
        try:
            if csv_mode:
                pts, name = read_csv(self.path), "UAD CSV • GHz"
            else:
                pts, name = read_project(self.path, self.unit.currentText())
            self.draw(pts)
            self.pts = pts
            self.source.setText(_vi(f"{self.path}   |   {name}   |   {len(pts)} samples"))
            self.save.setEnabled(True)
        except Exception as exc:
            self.clear()
            self.source.setText(_vi(str(self.path)))
            self.note.setText(
                _vi(f"Could not read results. {exc}  Save CST project and Reload, or open a UAD CSV.")
            )

    def draw(self, pts):
        best = min(pts, key=lambda p: abs(p.s))
        intervals = bands(pts)
        self.summary.setText(
            _vi(f"S11 min  {fmt(best.db)} dB    •    {fmt(best.f)} GHz    •    VSWR  {fmt(best.vswr)}")
        )
        a, b = self.figure.subplots(
            2, 1, sharex=True, gridspec_kw={"height_ratios": [2, 1]}
        )
        x = [p.f for p in pts]
        db = [p.db if p.s else -160 for p in pts]
        for ax, label in ((a, "S11 (dB)"), (b, "VSWR")):
            ax.set_facecolor("#141f2d")
            ax.set_ylabel(_vi(label), color="white")
            ax.tick_params(colors="#ceddea")
            ax.grid(alpha=0.15)
            ax.set_xlim(x[0], x[-1])
            ax.axvline(best.f, color="#ecb765", ls=":", lw=1)
            for spine in ax.spines.values():
                spine.set_color("#476175")
        a.plot(x, db, color="#5dcfff", lw=1.8)
        a.axhline(-10, color="#ffb96c", ls="--", lw=1.2)
        a.scatter([best.f], [best.db if best.s else -160], color="#ffce83", zorder=4)
        b.plot(
            x,
            [p.vswr if math.isfinite(p.vswr) else math.nan for p in pts],
            color="#5cdab1",
        )
        b.set_xlabel(_vi("Frequency (GHz)"), color="white")
        self.table.setRowCount(len(intervals))
        for i, (l, r, m) in enumerate(intervals):
            a.axvspan(
                x[0] if l is None else l,
                x[-1] if r is None else r,
                color="#4be6b0",
                alpha=0.10,
            )
            values = ["Open" if v is None else fmt(v) for v in (l, r)]
            values.extend(
                ["—" if None in (l, r) else fmt((r - l) * 1000), fmt(m.f), fmt(m.db)]
            )
            for j, v in enumerate(values):
                self.table.setItem(i, j, QTableWidgetItem(v))
        notes = []
        if not intervals:
            notes.append("No samples at or below −10 dB.")
        if any(l is None or r is None for l, r, _ in intervals):
            notes.append("Open = missing crossing. Widen the sweep.")
        if best in (pts[0], pts[-1]):
            notes.append("Minimum at sweep edge.")
        if any(not p.s for p in pts):
            notes.append("Exact zero plotted at −160 dB.")
        if any(abs(p.s) >= 1 for p in pts):
            notes.append(
                "VSWR omitted on plot for |S11| ≥ 1. Check data and normalization."
            )
        self.note.setText(
            _vi("  ".join(notes)
            or "Shading marks S11 ≤ −10 dB. Edges interpolated between samples.")
        )
        self.canvas.draw_idle()

    def write(self):
        if not self.pts:
            return
        dest, _ = QFileDialog.getSaveFileName(
            self, _vi("New CSV"), str(self.path.with_suffix(".S11.csv")), _vi("CSV (*.csv)")
        )
        if dest:
            try:
                export(Path(dest).with_suffix(".csv"), self.pts)
            except FileExistsError:
                QMessageBox.warning(
                    self, _vi("CSV"), _vi("Choose a new filename. Existing files are protected.")
                )
            except Exception as exc:
                QMessageBox.critical(self, _vi("CSV"), _vi(str(exc)))
