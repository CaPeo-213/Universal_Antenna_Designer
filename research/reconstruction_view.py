from gui.vi_qt import toolbar as _toolbar
"""Review a planar reconstruction, export it or generate a new CST project."""
from core.vi import vi as _vi
from gui.vi_qt import Choice as _VN_QComboBox

from gui.qt_canvas import PreviewCanvas
from gui.shared_settings import remember, root_of
from materials.metals import METALS
from materials.material_database import MaterialDatabase
from pathlib import Path
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QLineEdit,
    QLabel,
    QPushButton,
    QCheckBox,
    QComboBox,
    QFileDialog,
    QMessageBox,
    QTabWidget,
    QWidget,
)
from designs.design_manager import DesignManager
from .reconstruction import KIND, DEFAULTS, design, selected
from .reconstruction_export import render, settings, write_bundle
from .database import digest
from cst_engine.pdf_generation import plan, submit, new_path

LABELS = dict(
    substrate="Substrate",
    frequency_ghz="Reference (GHz)",
    epsilon_r="Relative permittivity",
    tan_delta="Loss tangent",
    substrate_height_mm="Substrate (mm)",
    copper_thickness_mm="metal thickness (mm)",
    padding_mm="Extra margin (mm)",
)


def note(text):
    label = QLabel()
    label.setTextFormat(Qt.PlainText)
    label.setText(_vi(text))
    label.setWordWrap(True)
    return label


class ReconstructionDialog(QDialog):
    def __init__(self, parent, params, data=None, host=None):
        super().__init__(parent)
        pro_key=params.get("library_id")
        self.setWindowTitle(_vi("UAD • "+pro_key if pro_key else "UAD • Geometry Reconstruction"))
        self.resize(1090, 715)
        self.host = host
        self.sending = False
        self.params = dict(params)
        layout = QVBoxLayout(self)
        layout.addWidget(
            note(
                ("Antenna Library Pro • "+pro_key+" • Kích thước cố định sau khi chuyển sang CAD.") if pro_key else
                f'Page {params["source_page"]}  •  Figure {params["source_figure"]}  •  '
                f'{params["layer"].upper()}  •  {params["px_per_mm"]:.5f} px/mm  •  '
                f'{params["scale_status"]}  •  {params["slot_count"]} detected openings'
            )
        )
        body = QHBoxLayout()
        layout.addLayout(body, 1)
        controls = QWidget()
        controls.setMaximumWidth(370)
        left = QVBoxLayout(controls)
        body.addWidget(controls)
        self.options = _VN_QComboBox()
        self.options.setSizeAdjustPolicy(
            QComboBox.AdjustToMinimumContentsLengthWithIcon
        )
        self.options.setMinimumContentsLength(24)
        self.options.addItem("Editable defaults" if data else "Saved values", {})
        left.addWidget(self.options)
        hints, records = settings(data, params) if data else ({}, [])
        for item, values in records:
            self.options.addItem(
                f'P{item["page"]} • {values["substrate"]} • {item["location"]}', values
            )
        initial = {k: params[k] for k in DEFAULTS}
        self.initial = dict(initial, **hints)
        if hints:
            self.options.setItemText(0, _vi("Page suggestions + defaults"))
        self.assumptions = note("")
        left.addWidget(self.assumptions)
        self.form = QFormLayout()
        left.addLayout(self.form)
        self.metal = _VN_QComboBox()
        self.metal.addItems(list(METALS))
        self.metal.setCurrentText(params["material"] if data is None else "Copper")
        root = root_of(host if host is not None else parent)
        remember(self.metal, root, "metal", data is not None)
        self.metal.currentTextChanged.connect(self.changed)
        self.form.addRow(_vi("Conductor"), self.metal)
        self.db_board = _VN_QComboBox()
        self.db_board.addItem("PDF / manual")
        for m in MaterialDatabase().list_materials("dielectric"):
            self.db_board.addItem(m["name"], m)
        self.form.addRow(_vi("Dielectric"), self.db_board)
        remember(self.db_board, root, "substrate", False)
        self.db_board.currentIndexChanged.connect(self.library_board)
        self.inputs = {}
        for k, title in LABELS.items():
            field = QLineEdit(str(params[k]))
            self.inputs[k] = field
            self.form.addRow(_vi(title), field)
            field.textChanged.connect(self.changed)
        self.quality = _VN_QComboBox()
        self.quality.addItems(["Biên gốc", "Làm thẳng • 1 px", "Làm thẳng • 2 px"])
        self.quality.setCurrentIndex(1 if data is not None else 0)
        self.quality.currentIndexChanged.connect(self.changed)
        self.form.addRow(_vi("Đường biên"), self.quality)
        self.ground = QCheckBox(_vi("Add full metal ground on back"))
        self.ground.setChecked(params["full_ground"])
        self.ground.setEnabled(
            params["layer"] == "top" and not params.get("back_tiles_px")
        )
        if params.get("back_tiles_px"):
            self.ground.setText(_vi("DGS • Đã ghép mặt sau"))
        self.ground.toggled.connect(self.changed)
        left.addWidget(self.ground)
        self.mirror = QCheckBox(_vi("Lật mặt sau theo X"))
        self.mirror.setVisible(bool(params.get("back_tiles_px")))
        self.mirror.toggled.connect(self.changed)
        left.addWidget(self.mirror)
        board = (
            "Board inferred from the colour region."
            if params["board_detected"]
            else "Board estimated from the conductor bounds plus margin."
        )
        left.addWidget(
            note(board + " Review all dimensions and layer assumptions before export.")
        )
        self.merge = QCheckBox(_vi("Merge edge-connected metal in CST"))
        self.merge.setChecked(True)
        self.merge.setToolTip(
            _vi("Keep separate islands, substrate and back ground independent.")
        )
        left.addWidget(self.merge)
        self.vector = _VN_QComboBox()
        for text, val in [
            ("Khối chữ nhật", None),
            ("Vector • 0 px", 0.0),
            ("Vector • 0,75 px", 0.75),
            ("Vector • 1,1 px", 1.1),
            ("Vector • 1,5 px", 1.5),
        ]:
            self.vector.addItem(text, val)
        self.form.addRow(_vi("CST"), self.vector)
        tol = params.get("vector_tol", 1.1 if data is not None else None)
        idx = 0 if tol is None else self.vector.findData(tol)
        if idx < 0:
            self.vector.addItem(f"Vector • {tol:g} px", tol)
            idx = self.vector.count() - 1
        self.vector.setCurrentIndex(idx)
        self.merge.setEnabled(idx == 0)
        self.vector.currentIndexChanged.connect(lambda i: self.merge.setEnabled(i == 0))
        self.vector.currentIndexChanged.connect(self.changed)
        left.addStretch()
        self.update_button = QPushButton(_vi("Update preview"))
        self.update_button.clicked.connect(self.refresh)
        action_row = QHBoxLayout()
        action_row.addWidget(self.update_button)
        self.param_button = QPushButton(_vi("Tham số hình học…"))
        self.param_button.clicked.connect(self.param_geometry)
        action_row.addWidget(self.param_button)
        left.addLayout(action_row)
        self.tabs = QTabWidget()
        body.addWidget(self.tabs, 1)
        self.canvases = []
        for title in ["2D pattern", "3D stack"] + (
            ["Bottom • DGS"] if params.get("back_tiles_px") else []
        ):
            w = QWidget()
            v = QVBoxLayout(w)
            canvas = PreviewCanvas(Figure(figsize=(6, 4)))
            canvas.enable_pointer_zoom()
            v.addWidget(_toolbar(canvas, w))
            v.addWidget(canvas, 1)
            self.canvases.append(canvas)
            self.tabs.addTab(w, _vi(title))
        self.status = note("")
        layout.addWidget(self.status)
        bar = QHBoxLayout()
        layout.addLayout(bar)
        self.save = QPushButton(_vi("Export model…"))
        self.save.clicked.connect(self.export)
        self.generate = QPushButton(_vi("Generate in CST"))
        self.generate.setAutoDefault(False)
        self.generate.setToolTip(
            _vi("Create a new .cst file with the reviewed geometry. No solver run.")
        )
        self.generate.clicked.connect(self.generate_cst)
        self.optimize_btn = QPushButton(_vi("Optimize in CST…"))
        self.optimize_btn.setAutoDefault(False)
        self.optimize_btn.clicked.connect(self.optimize)
        self.review = QPushButton(_vi("So sánh vector…"))
        self.review.clicked.connect(self.review_vectors)
        self.edit_button = QPushButton(_vi("Chỉnh hình học…"))
        self.edit_button.clicked.connect(self.edit_geometry)
        self.reset_button = QPushButton(_vi("Bỏ bản sửa"))
        self.reset_button.clicked.connect(self.reset_geometry)
        bar.addWidget(self.edit_button)
        bar.addWidget(self.reset_button)
        bar.addWidget(self.review)
        bar.addWidget(self.optimize_btn)
        bar.addStretch()
        bar.addWidget(self.save)
        bar.addWidget(self.generate)
        close = QPushButton(_vi("Close"))
        close.clicked.connect(self.reject)
        bar.addWidget(close)
        self.from_pdf = bool(data)
        self.hints = hints
        self.options.currentIndexChanged.connect(self.material)
        self.material(0)
        self.refresh()

    def library_board(self, index):
        m = self.db_board.currentData()
        if m:
            for key in ("epsilon_r", "tan_delta"):
                self.inputs[key].setText(str(m[key]))
            self.inputs["substrate"].setText(m["name"])
            self.assumptions.setText(_vi("Library values. Check substrate thickness."))
        else:
            self.material(self.options.currentIndex())

    def material(self, index):
        self.db_board.blockSignals(True)
        self.db_board.setCurrentIndex(0)
        self.db_board.blockSignals(False)
        values = self.options.currentData() or {}
        if index:
            for k in ("substrate", "epsilon_r", "tan_delta", "substrate_height_mm"):
                self.inputs[k].setText(str(values.get(k, "")))
        else:
            for k, v in self.initial.items():
                self.inputs[k].setText(str(v))
        if not self.from_pdf:
            self.assumptions.setText(_vi("Settings from the saved design."))
        elif index:
            self.assumptions.setText(
                _vi("Selected PDF row. Fill missing fields. Check frequency and metal thickness separately.")
            )
        else:
            missing = [LABELS[k] for k in DEFAULTS if k not in self.hints]
            self.assumptions.setText(
                _vi("Review defaults • " + ", ".join(missing)
                if missing
                else "Review PDF suggestions.")
            )

    def changed(self, *_):
        if hasattr(self, "save"):
            self.param_button.setEnabled(False)
            self.edit_button.setEnabled(False)
            self.review.setEnabled(False)
            self.save.setEnabled(False)
            self.generate.setEnabled(False)
            self.optimize_btn.setEnabled(False)
            self.status.setText(_vi("Settings changed. Update preview to export."))

    def param_geometry(self):
        from .parametric_view import ParameterDialog

        dialog = ParameterDialog(self, self.current)
        if dialog.exec():
            for key in ("edited_mm", "parametric"):
                if key in dialog.current:
                    self.params[key] = dialog.current[key]
                else:
                    self.params.pop(key, None)
            self.refresh()
        dialog.deleteLater()

    def edit_geometry(self):
        from .vector_edit_view import EditDialog

        if (
            "parametric" in self.current
            and QMessageBox.question(
                self,
                _vi("UAD"),
                _vi("Chỉnh trực tiếp sẽ cố định kích thước hiện tại và bỏ ràng buộc nếu nhấn Áp dụng. Tiếp tục?"),
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        fixed = dict(self.current)
        fixed.pop("parametric", None)
        dialog = EditDialog(self, fixed)
        dialog.setWindowState(Qt.WindowMaximized)
        if dialog.exec():
            self.params.pop("parametric", None)
            self.params["edited_mm"] = dialog.editor.parameters()["edited_mm"]
            for key in dialog.thickness:
                self.inputs[key].setText(str(dialog.editor.p[key]))
            self.refresh()
        dialog.deleteLater()

    def reset_geometry(self):
        if (
            QMessageBox.question(
                self,
                _vi("UAD"),
                _vi("Bỏ mọi chỉnh sửa và quay lại TOP trống?" if self.params.get("blank_top")
                else "Bỏ mọi chỉnh sửa và dựng lại từ mặt nạ?"),
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            == QMessageBox.Yes
        ):
            self.params.pop("parametric", None)
            if self.params.get("blank_top"):
                from .new_sketch import board
                self.params["edited_mm"] = board(
                    self.params["pattern_x_mm"], self.params["pattern_y_mm"], 0, 0,
                    editable_back=bool(self.params.get("back_tiles_px")), blank_top=True,
                )["edited_mm"]
            else:
                self.params.pop("edited_mm", None)
            self.refresh()

    def review_vectors(self):
        from .vector_review_view import ReviewDialog

        dialog = ReviewDialog(self, self.current)
        if dialog.exec() and dialog.apply.isEnabled():
            self.vector.setCurrentIndex(self.vector.findData(dialog.tolerance))
            self.refresh()
        dialog.deleteLater()

    def refresh(self):
        self.param_button.setEnabled(False)
        edited = "edited_mm" in self.params
        self.reset_button.setVisible(edited and "library_id" not in self.params and "fractal_recipe" not in self.params)
        for control in (self.vector, self.quality, self.mirror):
            control.setEnabled(not edited)
        self.edit_button.setEnabled(False)
        self.review.setEnabled(False)
        self.optimize_btn.setEnabled(False)
        self.save.setEnabled(False)
        self.generate.setEnabled(False)
        try:
            p = dict(
                self.params,
                material=self.metal.currentText(),
                full_ground=self.ground.isChecked(),
            )
            if self.mirror.isChecked() and p.get("back_tiles_px"):
                width = p["crop_px"][2] - p["crop_px"][0]
                p["back_tiles_px"] = [
                    [width - u, c, width - a, v]
                    for a, c, u, v in self.params["back_tiles_px"]
                ]
                p.pop("feed_px", None)
            if self.params["full_ground"] != p["full_ground"]:
                p.pop("feed_px", None)
            for k, edit in self.inputs.items():
                text = edit.text().strip()
                if k != "substrate":
                    try:
                        text = float(text.replace(",", "."))
                    except ValueError:
                        raise ValueError("Check input • " + LABELS[k]) from None
                p[k] = text
            from .straighten import clean

            p, changed = clean(p, self.quality.currentIndex())
            if self.vector.currentIndex():
                p["vector_tol"] = self.vector.currentData()
            else:
                p.pop("vector_tol", None)
            obj = design(p)
            self.current = obj["parameters"]
            for i, canvas in enumerate(self.canvases):
                render(self.current, i == 1, canvas.figure, rear=i == 2)
                canvas.draw_idle()
            d = obj["calculated_dimensions"]
            self.status.setText(
                _vi(f'Board {d["board_x_mm"]:.3f} × {d["board_y_mm"]:.3f} mm   •   '
                f'{d["metal_tiles"]} + {d.get("back_tiles",0)} tiles • {changed} px chỉnh   •   Pattern area {d["metal_area_mm2"]:.3f} mm²')
            )
            if d.get("vector"):
                v = d["vector"]
                self.status.setText(
                    _vi(f'Vector • {v["islands"]} vùng • {v["holes"]} lỗ • U {v["U"]} • L {v["L"]} • {v["diagonal"]} xiên • {v["circles"]} tròn • {v["arcs"]} cung • {v["vertices"]} đỉnh • {v["exact_fallback"]} đường bao giữ biên pixel')
                )
            if "parametric" in self.current:
                self.status.setText(_vi(f"{len(self.current['parametric']['rules'])} ràng buộc • " + self.status.text()))
            elif edited:
                self.status.setText(_vi("Đã chỉnh • " + self.status.text()))
            self.param_button.setEnabled("vector_tol" in self.current and self.current.get("edited_mm") != [])
            self.edit_button.setEnabled("vector_tol" in self.current)
            self.review.setEnabled("vector_tol" in self.current and not edited)
            self.save.setEnabled(True)
            self.generate.setEnabled(self.host is not None)
            self.optimize_btn.setEnabled(self.host is not None)
        except (ValueError, ArithmeticError) as exc:
            self.status.setText(_vi(str(exc)))

    def optimize(self):
        if self.sending or self.host is None:
            return
        self.refresh()
        if self.save.isEnabled():
            from gui.library_opt import launch

            launch(self, design(self.current), self.host.project_dir)

    def generate_cst(self):
        if self.sending or not self.generate.isEnabled() or self.host is None:
            return
        host = self.host
        try:
            build = plan(self.current, self.merge.isChecked())
            p = build.record["parameters"]
            d = build.record["calculated_dimensions"]
            stem = f'UAD_PDF_p{p["source_page"]}_fig{p["source_figure"]}'
            file, _ = QFileDialog.getSaveFileName(
                self,
                _vi("New CST project"),
                str(host.project_dir / (stem + ".cst")),
                _vi("CST Project (*.cst)"),
                options=QFileDialog.DontConfirmOverwrite,
            )
            if not file:
                return
            target = new_path(file)
        except (OSError, ValueError, ArithmeticError) as exc:
            QMessageBox.warning(self, _vi("Check CST output"), _vi(str(exc)))
            return
        details = [
            "New MWS project",
            str(target),
            "",
            f'Board {d["board_x_mm"]:.3f} × {d["board_y_mm"]:.3f} mm • {p["layer"].upper()}',
            f'Substrate {p["substrate"]} • εr {p["epsilon_r"]:g} • tan δ {p["tan_delta"]:g}',
            f'h {p["substrate_height_mm"]:g} mm • {p["material"]} {p["copper_thickness_mm"]:g} mm',
            f'{p["frequency_ghz"]:g} GHz loss reference • Scale {p["scale_status"]}',
            (
                f'Vector • {build.islands} vùng • {d["vector"]["holes"]} lỗ'
                if d.get("vector")
                else f'{d["metal_tiles"]} tiles • {build.islands} connected regions • {build.joins} joins'
            ),
            "Full back ground: "
            + (
                "DGS" if p.get("back_tiles_px") else "yes" if p["full_ground"] else "no"
            ),
        ]
        if build.islands > 1:
            details.append("Check disconnected conductors and feed gaps.")
        if not host.is_connected():
            details.append("UAD will connect to CST before creating the project.")
        details.extend(["", "No ports or solver run. Continue?"])
        confirm = QMessageBox(self)
        confirm.setWindowTitle(_vi("Generate in CST"))
        confirm.setTextFormat(Qt.PlainText)
        confirm.setText(_vi("\n".join(details)))
        confirm.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        confirm.setDefaultButton(QMessageBox.No)
        if confirm.exec() != QMessageBox.Yes:
            return

        def progress(text):
            self.status.setText(_vi(text))
            self.status.repaint()
            host.log("[PDF to CST] " + text)

        self.sending = True
        self.optimize_btn.setEnabled(False)
        self.generate.setEnabled(False)
        self.setCursor(Qt.WaitCursor)
        try:
            result = submit(
                host.vba_engine,
                build,
                target,
                host.project_dir / "antenna_designs",
                progress,
            )
        except Exception as exc:
            self.status.setText(_vi("CST generation stopped. See the project log."))
            host.log("[PDF to CST] " + str(exc))
            QMessageBox.critical(self, _vi("Generate in CST"), _vi(str(exc)))
            return
        finally:
            self.unsetCursor()
            self.sending = False
            self.generate.setEnabled(True)
            self.optimize_btn.setEnabled(True)
            host.sync()
        msg = f'Saved {result["project"]}\nHistory entries: {result["history"]}\n' + (
            result["warning"] or f'Design record: {result["record"]}'
        )
        self.status.setText(_vi(str(result["project"])))
        host.log("[PDF to CST] " + msg)
        notify = QMessageBox.warning if result["warning"] else QMessageBox.information
        notify(
            self,
            "CST project saved",
            msg + "\nInspect the geometry in CST before adding ports.",
        )

    def export(self):
        parent = QFileDialog.getExistingDirectory(
            self, _vi("Choose parent folder for a new model")
        )
        if not parent:
            return
        stem = f'UAD_p{self.current["source_page"]}_fig{self.current["source_figure"]}'
        try:
            folder = Path(parent) / stem
            i = 1
            while folder.exists():
                folder = Path(parent) / f"{stem}_{i}"
                i += 1
            write_bundle(self.current, folder)
            self.status.setText(_vi("Saved • " + str(folder)))
        except (OSError, ValueError, RuntimeError) as exc:
            QMessageBox.warning(self, _vi("Export"), _vi(str(exc)))


def launch(parent, data, index, out, pdf):
    try:
        if digest(pdf) != data["sha256"]:
            raise ValueError("Source changed. Reopen extraction.")
        p = selected(data, index, out)
        dlg = ReconstructionDialog(parent, p, data, host=parent.host)
        dlg.exec()
        dlg.deleteLater()
    except (ValueError, OSError, IndexError, KeyError) as exc:
        QMessageBox.warning(parent, _vi("Reconstruction"), _vi(str(exc)))


def reopen(parent, path):
    try:
        obj = DesignManager.load_design(path)
        if obj["antenna_type"] != KIND:
            raise ValueError("Choose the design.json of a PDF planar model.")
        dlg = ReconstructionDialog(parent, obj["parameters"], host=parent)
        dlg.exec()
        dlg.deleteLater()
    except (
        ValueError,
        OSError,
        TypeError,
        AttributeError,
        KeyError,
        OverflowError,
    ) as exc:
        QMessageBox.warning(parent, _vi("Reconstruction"), _vi(str(exc)))
