import json
import math
import os
import tempfile
from pathlib import Path


class MaterialDatabase:
    DEFAULT_PATH = Path(__file__).resolve().parents[1] / "config" / "materials.json"

    def __init__(self, database_path=None):
        self.database_path = Path(database_path or self.DEFAULT_PATH)

        self.materials = []
        self.load()

    @staticmethod
    def validate(material):
        name = str(material.get("name", "")).strip()
        material_type = material.get("type")

        if not name:
            raise ValueError("Material name cannot be empty.")

        if material_type not in ("dielectric", "conductor"):
            raise ValueError("Invalid material type.")

        result = {
            "name": name,
            "type": material_type,
            "builtin": bool(material.get("builtin", False)),
        }

        if material_type == "dielectric":
            epsilon_r = float(material["epsilon_r"])
            tan_delta = float(material["tan_delta"])

            if not math.isfinite(epsilon_r):
                raise ValueError("Invalid relative permittivity.")

            if not 1 <= epsilon_r <= 1000:
                raise ValueError("Relative permittivity must be between 1 and 1000.")

            if not math.isfinite(tan_delta) or not 0 <= tan_delta <= 1:
                raise ValueError("Loss tangent must be between 0 and 1.")

            result["epsilon_r"] = epsilon_r
            result["tan_delta"] = tan_delta

        else:
            conductivity = material.get("conductivity_s_m")

            if conductivity is None and name.casefold() == "pec" and result["builtin"]:
                result["conductivity_s_m"] = None

            else:
                conductivity = float(conductivity)

                if not math.isfinite(conductivity) or conductivity <= 0:
                    raise ValueError("Conductivity must be a positive number.")

                result["conductivity_s_m"] = conductivity

        return result

    def load(self):
        if not self.database_path.is_file():
            raise FileNotFoundError(
                f"Material database not found: {self.database_path}"
            )

        with self.database_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        materials = [self.validate(material) for material in data["materials"]]

        names = [material["name"].casefold() for material in materials]

        if len(names) != len(set(names)):
            raise ValueError("Duplicate material names found in database.")

        self.materials = materials

    def _save(self, materials):
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.database_path.parent, delete=False
            ) as file:
                temp_path = Path(file.name)

                json.dump(
                    {"materials": materials},
                    file,
                    indent=4,
                    ensure_ascii=False,
                    allow_nan=False,
                )

            os.replace(temp_path, self.database_path)

        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()

        self.materials = materials

    def list_materials(self, material_type=None):
        return [
            dict(material)
            for material in self.materials
            if (material_type is None or material["type"] == material_type)
        ]

    def get_material(self, name):
        name = str(name).strip().casefold()

        for material in self.materials:
            if material["name"].casefold() == name:
                return dict(material)

        raise KeyError(f"Material not found: {name}")

    def add_material(self, material):
        self.load()

        material = dict(material)
        material["builtin"] = False

        material = self.validate(material)

        for existing in self.materials:
            if existing["name"].casefold() == material["name"].casefold():
                raise ValueError("Material already exists.")

        updated = self.materials + [material]
        self._save(updated)

        return dict(material)

    def update_material(self, old_name, material):
        self.load()
        old_material = self.get_material(old_name)

        if old_material["builtin"]:
            raise ValueError("Built-in materials cannot be modified.")

        material = dict(material)
        material["builtin"] = False
        material = self.validate(material)

        updated = []

        for existing in self.materials:
            if existing["name"].casefold() == old_name.strip().casefold():
                updated.append(material)

            else:
                if existing["name"].casefold() == material["name"].casefold():
                    raise ValueError("Material name already exists.")

                updated.append(existing)

        self._save(updated)

        return dict(material)

    def delete_material(self, name):
        self.load()
        material = self.get_material(name)

        if material["builtin"]:
            raise ValueError("Built-in materials cannot be deleted.")

        updated = [
            item
            for item in self.materials
            if (item["name"].casefold() != name.strip().casefold())
        ]

        self._save(updated)
