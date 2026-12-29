"""Library Pro end-to-end geometry, ports, CAD, persistence and Qt."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from antennas.pro import build, TEMPLATES
from antennas.catalog import REGISTRY
from designs.design_manager import DesignManager
from gui.library_opt import targets
from research.reconstruction import macro, design
from research.reconstruction_export import write_bundle
from research.vector_edit import Editor
from research.vector_export import scene
from research.vector_geometry import model
from simulation.optimization import variant
from tests.qt_support import application, create_test_window, dispose_window


def validate_template(self, key):
    p = build(key)
    self.assertEqual(p["library_id"], key)
    dipole = "dipole" in key
    shapes = model(p)
    self.assertEqual(sum(q["layer"] == "top" for q in shapes), 2 if dipole else 1)
    self.assertIn("Pattern", scene(p))
    self.assertIn("With Extrude", macro(p))
    if "dgs" in key:
        self.assertTrue(
            any(len(q["rings"]) > 1 and q["layer"] == "bottom" for q in shapes)
        )
    p["feed_px"] = [[110, 120], [130, 120]] if dipole else [[120, 235]]
    record = design(p)
    self.assertIn("pdf_port", record["calculated_dimensions"])
    with TemporaryDirectory() as tmp:
        path = DesignManager.save_design(Path(tmp) / "test.json", record)
        self.assertEqual(DesignManager.load_design(path)["parameters"], p)
    other = build(
        key,
        frequency_ghz=0.9205,
        substrate_height_mm=0.508,
        epsilon_r=3.55,
        substrate="RO4003C",
        tan_delta=0.0027,
    )
    self.assertGreater(other["pattern_x_mm"], p["pattern_x_mm"])
    self.assertEqual(len(model(other)), len(shapes))


class LibraryProTests(unittest.TestCase):
    def test_distinct(self):
        self.assertEqual(len(TEMPLATES), 42)
        self.assertGreater(len(TEMPLATES) + len(REGISTRY.search()), 50)
        self.assertEqual(
            len({json.dumps(build(k)["edited_mm"]) for k in TEMPLATES}), 42
        )

    def test_limits(self):
        for key in ("frequency_ghz", "size", "epsilon_r", "substrate_height_mm"):
            with self.assertRaises(ValueError):
                build("pro_slot_patch_u", **{key: 0})

    def test_scale(self):
        p = build("pro_printed_dipole_bowtie")
        p["feed_px"] = [[110, 120], [130, 120]]
        seed = design(p)
        rec = variant(seed, {"pattern_x_mm": p["pattern_x_mm"] * 1.05}, targets(seed))
        self.assertAlmostEqual(
            rec["calculated_dimensions"]["metal_area_mm2"],
            1.05 * seed["calculated_dimensions"]["metal_area_mm2"],
        )
        self.assertEqual(seed["parameters"], p)

    def test_bundle(self):
        e = Editor(build("pro_dgs_patch_dumbbell"))
        e.change(1, 1, "delete")
        with TemporaryDirectory() as tmp:
            folder = write_bundle(e.parameters(), Path(tmp) / "export")
            for name in [
                "model.obj",
                "contours.dxf",
                "geometry.bas",
                "bottom_view.png",
            ]:
                self.assertTrue((folder / name).stat().st_size)
            p = DesignManager.load_design(folder / "design.json")["parameters"]
            self.assertEqual(e.data, Editor(p).data)

    def test_designer(self):
        app = application()
        with TemporaryDirectory() as tmp:
            w = create_test_window(
                dict(default_project_dir=tmp, cst_install_dir=tmp, python_api_paths=[])
            )
            try:
                l = w.show_library()
                l.search.setText("pro_slot_patch_u")
                self.assertEqual(l.items.count(), 1)
                self.assertTrue(l.open_button.isEnabled(), l.status.text())
                l.inputs.frequency.setValue(2.45)
                l.inputs.material.setCurrentText("Rogers RO4003C")
                l.inputs.h.setValue(0.508)
                self.assertFalse(l.open_button.isEnabled())
                l.inputs.refresh.click()
                self.assertEqual(l.pro_params["frequency_ghz"], 2.45)
                self.assertEqual(l.pro_params["substrate_height_mm"], 0.508)
                self.assertEqual(l.pro_params["substrate"], "Rogers RO4003C")
                with patch(
                    "research.reconstruction_view.ReconstructionDialog.exec",
                    return_value=0,
                ) as run:
                    l.open_button.click()
                    run.assert_called_once()
                l.search.setText("pro_printed_dipole")
                self.assertTrue(l.preview.tabs.isTabVisible(l.rear_index))
                self.assertTrue(l.rear.figure.axes[0].patches)
                l.search.setText("circular")
                self.assertTrue(l.preview.solids)
                self.assertEqual(w.vba_engine.history_count, 0)
            finally:
                dispose_window(w)
                app.processEvents()


for template in TEMPLATES:
    setattr(
        LibraryProTests,
        "test_" + template,
        lambda self, key=template: validate_template(self, key),
    )
