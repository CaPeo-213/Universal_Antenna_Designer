import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from antennas.fractal import model as fractal
from research import reconstruction
from antennas.slotted import model as slotted
from antennas.yagi import model as yagi
from antennas.dipole import model as dipole
from antennas.monopole import model as monopole
from antennas.patch.patch_parameters import (
    normalize_antenna_type,
    normalize_parameters,
    resolve_dimensions,
)
from core.config import VERSION
from materials.metals import METALS, BUILTINS

MODELS = {
    key: model
    for model in (dipole, monopole, yagi, fractal, slotted, reconstruction)
    for key in model.TEMPLATES
}


class DesignManager:
    @staticmethod
    def create_design(
        antenna_type,
        parameters,
        material_name="Custom (manual)",
        name=None,
        status="draft",
        project_path=None,
    ):

        if antenna_type in MODELS:
            model = MODELS[antenna_type]
            normalized = model.normalize(antenna_type, parameters)
            dimensions = model.calculate(antenna_type, normalized)
            material_name = normalized["material"]
            default_name = model.TEMPLATES[antenna_type][0]
        else:
            antenna_type = normalize_antenna_type(antenna_type)
            normalized = normalize_parameters(antenna_type, parameters)
            dimensions = resolve_dimensions(antenna_type, normalized)
            default_name = f"{antenna_type.title()} Patch"
        if status not in ("draft", "vba_submitted"):
            raise ValueError("Invalid design status.")

        metal = normalized.get("conductor", normalized.get("material", "PEC"))
        extra = {} if metal in BUILTINS else {"conductivity_s_m": METALS[metal]}
        return {
            **extra,
            "version": VERSION,
            "name": (str(name).strip() if name else default_name),
            "timestamp": (datetime.now().astimezone().isoformat(timespec="seconds")),
            "antenna_type": antenna_type,
            "material_name": str(material_name),
            "geometry_mode": dimensions["geometry_mode"],
            "parameters": normalized,
            "calculated_dimensions": dimensions,
            "status": status,
            "project_path": (str(project_path) if project_path else ""),
        }

    @classmethod
    def load_design(cls, path):

        path = Path(path)

        if not path.is_file():
            raise FileNotFoundError(str(path))

        with path.open("r", encoding="utf-8-sig") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid design file.")

        if "antenna_type" not in data:
            raise ValueError("Antenna type is missing.")

        if not isinstance(data.get("parameters"), dict):
            raise ValueError("Design parameters are missing or invalid.")

        # Rebuild the design using the saved inputs,
        # not the previously calculated dimensions.
        record = cls.create_design(
            antenna_type=data["antenna_type"],
            parameters=data["parameters"],
            material_name=data.get("material_name", "Custom (manual)"),
            name=data.get("name", path.stem),
            # Opening a JSON file does not activate
            # or modify any CST project.
            status="draft",
        )

        if "conductivity_s_m" in data and data["conductivity_s_m"] != record.get(
            "conductivity_s_m"
        ):
            raise ValueError(
                "Conductivity has changed. Restore the saved conductor in Material Manager."
            )
        return record

    @staticmethod
    def normalize_path(path):

        path = Path(path)

        if path.suffix.lower() != ".json":
            path = path.with_suffix(".json")

        return path

    @classmethod
    def save_design(cls, path, design, overwrite=False):

        path = cls.normalize_path(path)

        path.parent.mkdir(parents=True, exist_ok=True)

        # Validate and regenerate data before writing.
        data = cls.create_design(
            antenna_type=design["antenna_type"],
            parameters=design["parameters"],
            material_name=design.get("material_name", "Custom (manual)"),
            name=design.get("name"),
            status=design.get("status", "draft"),
            project_path=design.get("project_path"),
        )

        content = json.dumps(data, indent=4, ensure_ascii=False, allow_nan=False)

        if not overwrite:
            created = False

            try:
                with path.open("x", encoding="utf-8") as file:
                    created = True

                    file.write(content)

            except Exception:
                if created and path.exists():
                    path.unlink()

                raise

            return path

        # Atomic replacement when overwrite is approved.
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=path.parent, delete=False
            ) as file:
                temp_path = Path(file.name)

                file.write(content)

            os.replace(temp_path, path)

        finally:
            if temp_path is not None and temp_path.exists():
                temp_path.unlink()

        return path

    @classmethod
    def save_unique(cls, directory, design):

        directory = Path(directory)

        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        suffix = uuid4().hex[:8]

        kind = design["antenna_type"]
        stem = kind if kind in MODELS else normalize_antenna_type(kind) + "_patch"
        filename = f"{stem}_{stamp}_{suffix}.json"

        return cls.save_design(directory / filename, design, overwrite=False)
