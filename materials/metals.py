"""Nominal conductivity presets in S/m, independent of dielectric selection."""

from collections.abc import Mapping
from hashlib import sha256
from materials.material_database import MaterialDatabase

BUILTINS = {
    "PEC": None,
    "Copper": 5.8e7,
    "Aluminum": 3.5e7,
    "Silver": 6.3e7,
    "Gold": 4.1e7,
    "Brass": 1.5e7,
}


class ConductorCatalog(Mapping):
    """Refresh when Material Manager replaces the database, including in the CST worker."""

    def _values(self):
        file = MaterialDatabase.DEFAULT_PATH
        stat = file.stat()
        version = (str(file), stat.st_mtime_ns, stat.st_size, stat.st_ino)
        if getattr(self, "version", None) != version:
            items = MaterialDatabase().list_materials("conductor")
            self.items_by_name = {
                **BUILTINS,
                **{m["name"]: m["conductivity_s_m"] for m in items},
            }
            self.version = version
        return self.items_by_name

    def __getitem__(self, key):
        return self._values()[key]

    def __iter__(self):
        return iter(self._values())

    def __len__(self):
        return len(self._values())


METALS = ConductorCatalog()


def metal_block(family, metal):
    if metal not in METALS:
        raise ValueError("Unknown conductor")
    if metal == "PEC":
        return "PEC", ""
    # Never interpolate user-defined material names into VBA.
    token = (
        metal
        if metal in BUILTINS
        else "Custom_" + sha256(metal.encode()).hexdigest()[:12]
    )
    name = f"UAD_{family}_{token}"
    return (
        name,
        f"""With Material
    .Reset
    .Name "{name}"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "1"
    .Mue "1"
    .Kappa "{METALS[metal]:.12g}"
    .Create
End With""",
    )


def patch_metal(code, metal):
    name, block = metal_block("Patch", metal)
    if not block:
        return code
    return code.replace("With Material", block + "\n\nWith Material", 1).replace(
        '.Material "PEC"', f'.Material "{name}"'
    )
