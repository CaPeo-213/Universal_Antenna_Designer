"""Page inspector for the offline extraction worker."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

import json
import shutil
import sys
from tempfile import TemporaryDirectory
from pathlib import Path
from PySide6.QtCore import QProcess, Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QTabWidget,
    QPlainTextEdit,
    QTableWidget,
    QTableWidgetItem,
    QComboBox,
    QScrollArea,
    QFileDialog,
    QAbstractItemView,
)
from .database import digest
from .recognition_view import RecognitionView
from .dielectric_view import DielectricView
from .geometry_view import GeometryView
from .dimension_view import DimensionView
from .dimension_mapping import write_mapping


def label():
    w = QLabel()
    w.setTextFormat(Qt.PlainText)
    w.setWordWrap(True)
    w.setTextInteractionFlags(Qt.TextSelectableByMouse)
    return w


def export_bundle(folder, parent, stem, data=None):
    for i in range(10000):
        target = Path(parent) / (stem[:80] + "_extract" + (f"_{i}" if i else ""))
        try:
            target.mkdir()
        except FileExistsError:
            continue
        try:
            for file in Path(folder).iterdir():
                shutil.copyfile(file, target / file.name)
            if data is not None:
                write_mapping(data["dimensions"], target)
                if "math_ocr" in data:
                    from .math_ocr import save

                    save(target, data["math_ocr"])
                if "equation_analysis" in data:
                    (target / "equations.json").write_text(
                        json.dumps(
                            dict(sha256=data["sha256"], **data["equation_analysis"]),
                            ensure_ascii=False,
                            indent=2,
                            allow_nan=False,
                        ),
                        encoding="utf8",
                    )
                if "geometry" in data:
                    (target / "geometry.json").write_text(
                        json.dumps(data["geometry"], ensure_ascii=False, indent=2),
                        encoding="utf8",
                    )
                (target / "extraction.json").write_text(
                    json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False),
                    encoding="utf-8",
                )
        except (OSError, ValueError):
            shutil.rmtree(target, ignore_errors=True)
            raise
        return target
    raise FileExistsError("Choose another folder")


class Extraction(QWidget):
    def __init__(self, host, path):
        super().__init__()
        self.host, self.path = host, path
        self.temp = TemporaryDirectory()
        self.out = Path(self.temp.name) / "out"
        self.data = None
        self.stopped = False
        layout = QVBoxLayout(self)
        self.status = label()
        self.status.setText(_vi("Extracting • " + path.name))
        layout.addWidget(self.status)
        bar = QHBoxLayout()
        layout.addLayout(bar)

        def button(title, slot):
            b = QPushButton(_vi(title))
            b.clicked.connect(slot)
            bar.addWidget(b)
            return b

        self.prev = button("‹", lambda: self.page.stepDown())
        self.page = QSpinBox()
        self.page.setPrefix("Page ")
        self.page.setMinimum(1)
        bar.addWidget(self.page)
        self.next = button("›", lambda: self.page.stepUp())
        self.source = button("Source PDF", self.open_source)
        bar.addStretch()
        self.cancel = button("Cancel", self.stop)
        self.params = button("Patch parameters…", self.review_patch)
        self.save = button("Export all…", self.export)
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        self.text = QPlainTextEdit()
        self.text.setReadOnly(True)
        self.tabs.addTab(self.text, _vi("Text"))
        self.grid = QTableWidget()
        self.grid.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.image = QLabel()
        self.image.setAlignment(Qt.AlignCenter)
        scroll = QScrollArea()
        scroll.setWidget(self.image)
        scroll.setWidgetResizable(True)
        scroll.setAlignment(Qt.AlignCenter)
        for title, body, method in [
            ("Tables", self.grid, self.table),
            ("Figures", scroll, self.figure),
        ]:
            panel = QWidget()
            box = QVBoxLayout(panel)
            choices = _VN_QComboBox()
            cap = label()
            box.addWidget(choices)
            box.addWidget(cap)
            box.addWidget(body, 1)
            choices.currentIndexChanged.connect(method)
            self.tabs.addTab(panel, _vi(title))
            if body is self.grid:
                self.tables, self.table_cap = choices, cap
            else:
                self.figures, self.figure_cap = choices, cap
        self.marks = QPlainTextEdit()
        self.marks.setReadOnly(True)
        self.tabs.addTab(self.marks, _vi("Sections && equations"))
        self.recognition = RecognitionView(self.open_evidence)
        self.tabs.addTab(self.recognition, _vi("Antenna Type"))
        self.dielectrics = DielectricView(self.open_evidence, self.review_material)
        self.tabs.addTab(self.dielectrics, _vi("Materials"))
        self.geometry_panel = GeometryView(self.open_evidence)
        self.geometry_panel.crop.clicked.connect(self.crop_pdf)
        self.tabs.addTab(self.geometry_panel, _vi("Geometry"))
        self.dimension_panel = DimensionView(self.open_evidence)
        self.tabs.addTab(self.dimension_panel, _vi("Dimension Mapping"))
        from .equation_view import EquationView

        self.eq_panel = EquationView(self)
        from .math_ocr_view import MathView

        self.math_panel = MathView(self)
        self.tabs.addTab(self.math_panel, _vi("Math OCR"))
        self.tabs.addTab(self.eq_panel, _vi("Equation Analysis"))
        from .auto_mapping_view import AutoMappingView

        self.auto_panel = AutoMappingView(self)
        self.tabs.addTab(self.auto_panel, _vi("Auto Mapping"))
        from .stage_view import StageView
        self.stage_panel = StageView(self)
        self.tabs.addTab(self.stage_panel,_vi("Antenna Variants"))
        self.dimension_panel.reconstruct.clicked.connect(self.reconstruct)
        self.geometry_panel.choice.currentIndexChanged.connect(
            self.dimension_panel.figure.setCurrentIndex
        )
        self.info = label()
        layout.addWidget(self.info)
        self.controls = [
            self.page,
            self.prev,
            self.next,
            self.source,
            self.save,
            self.params,
            self.tabs,
        ]
        for w in self.controls:
            w.setEnabled(False)
        self.page.valueChanged.connect(self.show_page)
        self.proc = QProcess(self)
        self.proc.setWorkingDirectory(str(Path(__file__).resolve().parents[1]))
        self.proc.readyReadStandardOutput.connect(self.progress)
        self.proc.finished.connect(self.finish)
        self.proc.errorOccurred.connect(self.failed)
        self.proc.start(
            sys.executable, ["-m", "research.extract", str(path), str(self.out)]
        )

    def failed(self, err):
        if not self.stopped:
            self.status.setText(_vi(self.proc.errorString()))
            self.cancel.setEnabled(False)

    def progress(self):
        while self.proc.canReadLine():
            line = bytes(self.proc.readLine()).decode(errors="replace").split()
            if len(line) == 3 and line[0] == "UAD_PROGRESS" and not self.stopped:
                self.status.setText(_vi(f"Extracting • {line[1]} / {line[2]} pages"))

    def finish(self, code, state):
        self.cancel.hide()
        if self.stopped:
            return
        try:
            if code or state != QProcess.NormalExit:
                reason = (
                    bytes(self.proc.readAllStandardError())
                    .decode(errors="replace")
                    .strip()
                )
                if "No module named 'pymupdf'" in reason:
                    reason = "Run python -m pip install PyMuPDF==1.26.5"
                raise ValueError(reason[-500:] or "Extraction failed")
            self.data = json.loads(
                (self.out / "extraction.json").read_text(encoding="utf8")
            )
            pages = self.data["pages"]
            result = self.data["recognition"]
            self.recognition.load(result)
            self.dielectrics.load(self.data["dielectrics"])
            self.geometry_panel.load(self.data["geometry"], self.out)
            self.dimension_panel.load(self.data["dimensions"], self.out)
            self.dimension_panel.figure.setCurrentIndex(
                self.geometry_panel.choice.currentIndex()
            )
            self.eq_panel.load(self.data["equation_analysis"], self.out)
            self.math_panel.load()
            self.auto_panel.load()
            self.stage_panel.load()
            self.page.setMaximum(len(pages))
            self.page.setSuffix(f" / {len(pages)}")
            self.status.setText(
                _vi("   •   ".join(
                    [
                        self.path.name,
                        (
                            result["family"]
                            if result["status"] == "Suggested"
                            else result["status"]
                        ),
                    ]
                    + [
                        f"{sum(len(p[k]) for p in pages)} {k}"
                        for k in ("tables", "figures", "warnings")
                    ]
                ))
            )
            for w in self.controls:
                w.setEnabled(True)
            self.show_page(1)
        except (OSError, ValueError) as e:
            self.status.setText(_vi(str(e) + " • Close this tab to retry."))

    def show_page(self, n):
        p = self.data["pages"][n - 1]
        self.current = p
        self.prev.setEnabled(n > 1)
        self.next.setEnabled(n < self.page.maximum())
        self.text.setPlainText(p["text"])
        self.info.setText(
            _vi("  ".join(p["warnings"])
            or "Verify detected items against the source PDF. Export before closing this tab.")
        )
        for i, (key, combo) in enumerate(
            [("tables", self.tables), ("figures", self.figures)], 1
        ):
            combo.clear()
            self.tabs.setTabText(i, _vi(f"{key.title()} ({len(p[key])})"))
            combo.addItems(
                [
                    f"{j} • {item['method']}  {item.get('category', '')}"
                    for j, item in enumerate(p[key], 1)
                ]
            )
        self.marks.setPlainText(
            "\n\n".join(
                k.upper()
                + "\n"
                + "\n".join(f"{x['text']}  •  {x['bbox']}" for x in p[k])
                for k in ("sections", "captions", "equations")
            )
        )

    def table(self, i):
        self.grid.setRowCount(0)
        self.grid.setColumnCount(0)
        self.table_cap.clear()
        if i < 0:
            return
        item = self.current["tables"][i]
        self.table_cap.setText(_vi(item["caption"]))
        rows = item["rows"]
        self.grid.setColumnCount(max(map(len, rows)))
        self.grid.setRowCount(len(rows))
        for r, row in enumerate(rows):
            for c, value in enumerate(row):
                self.grid.setItem(r, c, QTableWidgetItem(value))
        self.grid.resizeColumnsToContents()

    def figure(self, i):
        self.image.clear()
        self.figure_cap.clear()
        if i < 0:
            return
        item = self.current["figures"][i]
        self.figure_cap.setText(_vi(item["caption"]))
        pix = QPixmap(str(self.out / item["png"]))
        self.image.setPixmap(
            pix.scaled(780, 500, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        )

    def open_evidence(self, page):
        self.page.setValue(page)
        self.open_source()

    def open_source(self):
        try:
            if digest(self.path) != self.data["sha256"]:
                raise ValueError("Source has changed. Reopen extraction.")
            reader = self.host.open_file(self.path)
            if reader:
                reader.go(self.page.value() - 1)
        except (OSError, ValueError) as e:
            self.info.setText(_vi(str(e)))

    def export(self):
        parent = QFileDialog.getExistingDirectory(
            self, _vi("Export all pages"), str(self.path.parent)
        )
        if parent:
            try:
                self.info.setText(
                    _vi("Saved • "
                    + str(export_bundle(self.out, parent, self.path.stem, self.data)))
                )
            except (OSError, ValueError) as e:
                self.info.setText(_vi(str(e)))

    def stop(self):
        self.stopped = True
        self.cancel.setEnabled(False)
        self.status.setText(_vi("Cancelled. Close this tab to retry."))
        self.proc.kill()

    def release(self):
        if self.proc.state() != QProcess.NotRunning:
            self.stop()
            self.proc.waitForFinished(3000)
        self.temp.cleanup()

    def review_patch(self):
        self.review_material(None)

    def review_material(self, record):
        from .patch_review import review

        try:
            if digest(self.path) != self.data["sha256"]:
                raise ValueError("Source has changed. Reopen extraction.")
            review(self, self.data, self.path, record)
        except (OSError, ValueError) as exc:
            self.info.setText(_vi(str(exc)))

    def crop_pdf(self):
        from .crop_view import CropDialog
        from PySide6.QtWidgets import QMessageBox

        try:
            num = self.page.value()
            i = self.geometry_panel.choice.currentIndex()
            g = self.geometry_panel.records[i] if i >= 0 else None
            initial = g["pdf_box"] if g and g["page"] == num else None
            dlg = CropDialog(self, self.path, self.data, self.out, num, initial)
            if dlg.exec():
                self.geometry_panel.load(self.data["geometry"], self.out)
                self.dimension_panel.load(self.data["dimensions"], self.out)
                last = len(self.data["geometry"]["figures"]) - 1
                self.geometry_panel.choice.setCurrentIndex(last)
                self.dimension_panel.figure.setCurrentIndex(last)
                self.auto_panel.refresh()
                self.show_page(num)
            dlg.deleteLater()
        except Exception as e:
            QMessageBox.warning(self, _vi("PDF"), _vi(str(e)))

    def reconstruct(self):
        from .reconstruction_view import launch

        launch(
            self,
            self.data,
            self.dimension_panel.figure.currentIndex(),
            self.out,
            self.path,
        )
