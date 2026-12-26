import unittest
from dataclasses import replace
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from antennas.catalog import REGISTRY, build_registry
from antennas.patch.patch_registry import PatchRegistry
from antennas.registry import GeneratorRegistry
from cst_engine.vba_engine import VBAEngine
from tests.qt_support import application, create_test_window, dispose_window


class RegistryTests(unittest.TestCase):
    def test_aliases(self):
        for key in (" Circular Patch ", "circular_patch", "CIRCULAR", "tron"):
            self.assertEqual(REGISTRY.get(key).key, "circular")

    def test_unknown(self):
        for key in [None, "", "missing", "../custom"]:
            with self.assertRaises(ValueError):
                REGISTRY.create(key)

    def test_duplicate(self):
        r = build_registry()
        s = REGISTRY.get("circular")
        for item in (
            s,
            replace(s, key="new", aliases=("rectangular_patch",)),
            replace(s, key="new", aliases=("a", "A")),
        ):
            with self.assertRaises(ValueError):
                r.register(item)
        with self.assertRaises(ValueError):
            r.get("new")

    def test_filter(self):
        self.assertEqual(
            REGISTRY.search("patch tron", "Patch"), (REGISTRY.get("circular"),)
        )
        self.assertFalse(REGISTRY.search("patch", "Other"))

    def test_independent_parameters(self):
        params = {"frequency_ghz": 2.45}
        g = REGISTRY.create("rectangular", params)
        g.parameters["frequency_ghz"] = 1
        self.assertEqual(params["frequency_ghz"], 2.45)
        self.assertEqual(REGISTRY.generate("rectangular")[0]["frequency_ghz"], 3.8)

    def test_extension(self):
        provider = Mock()
        provider.register.side_effect = lambda reg: reg.register(
            replace(
                REGISTRY.get("rectangular"), key="sample", family="Custom", aliases=()
            )
        )
        r = build_registry([provider])
        self.assertIn("patch_length_mm", r.generate("sample")[0])
        self.assertFalse(REGISTRY.search(family="Custom"))

    def test_legacy(self):
        for key in ["rectangular", "circular"]:
            self.assertEqual(
                PatchRegistry.create(key).generate(), REGISTRY.generate(key)
            )

    def test_invalid_generator(self):
        r = GeneratorRegistry()
        s = REGISTRY.get("circular")
        with self.assertRaises(TypeError):
            r.register(replace(s, factory=None))
        r.register(replace(s, factory=lambda _: Mock(generate=lambda: ({}, ""))))
        with self.assertRaises(ValueError):
            r.generate("circular")

    def test_dispatch(self):
        controller = Mock()
        engine = VBAEngine(controller)
        for key in ("rectangular", "circular"):
            expected, code = REGISTRY.generate(key)
            self.assertEqual(engine.create_patch(key), expected)
            self.assertEqual(controller.execute_vba.call_args.args[1], code)
        self.assertEqual(engine.history_count, 2)

    def test_invalid_does_not_execute(self):
        controller = Mock()
        with self.assertRaises(ValueError):
            VBAEngine(controller).create_antenna("circular", {"frequency_ghz": 0})
        controller.execute_vba.assert_not_called()


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = application()

    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.w = create_test_window(
            dict(
                default_project_dir=tmp.name,
                cst_install_dir=tmp.name,
                python_api_paths=[],
            )
        )
        self.addCleanup(self.dispose)
        self.lib = self.w.show_library()

    def dispose(self):
        dispose_window(self.w)

    def test_tab(self):
        self.assertIs(self.lib, self.w.show_library())
        self.assertEqual(self.w.tabs.count(), 2)
        self.w.close_current()
        self.assertEqual(self.w.tabs.count(), 1)

    def test_preview(self):
        self.lib.search.setText("circular")
        self.assertTrue(self.lib.preview.solids)
        self.assertIn("Circular_Patch", self.lib.code.toPlainText())
        self.assertGreater(self.lib.dimensions.rowCount(), 0)
        self.assertEqual(self.w.vba_engine.history_count, 0)

    def test_empty(self):
        self.lib.search.setText("no matches here")
        self.assertFalse(self.lib.open_button.isEnabled())
        self.assertFalse(self.lib.preview.solids)
        self.assertFalse(self.lib.code.toPlainText())
        self.lib.search.clear()
        self.assertTrue(self.lib.open_button.isEnabled())

    def test_designer(self):
        with patch.object(self.w, "open_patch_designer") as run:
            self.lib.search.setText("circular")
            self.lib.open_button.click()
            run.assert_called_once_with("circular")
