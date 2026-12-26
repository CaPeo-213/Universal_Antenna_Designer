import json
import tempfile
import unittest
from pathlib import Path

from materials.material_database import MaterialDatabase


class TestMaterialDatabase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.database_path = Path(self.temp_dir.name) / "materials.json"

        data = {
            "materials": [
                {
                    "name": "FR4",
                    "type": "dielectric",
                    "epsilon_r": 4.3,
                    "tan_delta": 0.02,
                    "builtin": True,
                }
            ]
        }

        self.database_path.write_text(json.dumps(data), encoding="utf-8")

        self.database = MaterialDatabase(self.database_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load(self):
        material = self.database.get_material("FR4")

        self.assertEqual(material["epsilon_r"], 4.3)

    def test_custom_material_crud(self):
        self.database.add_material(
            {
                "name": "Test Substrate",
                "type": "dielectric",
                "epsilon_r": 2.5,
                "tan_delta": 0.003,
            }
        )

        self.database.update_material(
            "Test Substrate",
            {
                "name": "Test Substrate",
                "type": "dielectric",
                "epsilon_r": 2.6,
                "tan_delta": 0.002,
            },
        )

        reloaded = MaterialDatabase(self.database_path)

        self.assertEqual(reloaded.get_material("Test Substrate")["epsilon_r"], 2.6)

        self.database.delete_material("Test Substrate")

        with self.assertRaises(KeyError):
            self.database.get_material("Test Substrate")

    def test_protect_builtin(self):
        with self.assertRaises(ValueError):
            self.database.delete_material("FR4")

    def test_duplicate_material(self):
        with self.assertRaises(ValueError):
            self.database.add_material(
                {
                    "name": "fr4",
                    "type": "dielectric",
                    "epsilon_r": 4.0,
                    "tan_delta": 0.01,
                }
            )

    def test_invalid_epsilon(self):
        with self.assertRaises(ValueError):
            self.database.add_material(
                {
                    "name": "Invalid Material",
                    "type": "dielectric",
                    "epsilon_r": -2,
                    "tan_delta": 0.01,
                }
            )


if __name__ == "__main__":
    unittest.main()
