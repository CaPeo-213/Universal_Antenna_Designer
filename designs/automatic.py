"""Deterministic initial sizing. No solver calls or inferred RF measurements."""

from materials.metals import METALS
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from antennas.catalog import REGISTRY
from designs.design_manager import DesignManager
from simulation.setup import plan

# Pattern class, mechanical construction, reference plane, explanation.
FAMILIES = {
    "rectangular": (
        "broadside",
        "pcb",
        True,
        "Patch chữ nhật, đường cấp microstrip 50 Ω trên PCB.",
    ),
    "circular": (
        "broadside",
        "pcb",
        True,
        "Patch và đế tròn, cổng rời lệch tâm. Phân cực tuyến tính.",
    ),
    "dipole": ("omni", "rod", False, "Lưỡng cực đối xứng theo Z, không cần mặt đất."),
    "monopole": ("omni", "rod", True, "Đơn cực theo Z, có mặt đất vuông cạnh λ/2."),
    "yagi": (
        "endfire",
        "rod",
        False,
        "Yagi-Uda hướng +X, các chấn tử song song trục Z.",
    ),
}


@dataclass(frozen=True)
class Requirements:
    frequency_ghz: float = 3.8
    bandwidth_mhz: float = 100
    gain_dbi: float = 5
    s11_db: float = -15
    pattern: str = "auto"
    construction: str = "auto"
    ground: str = "auto"
    priority: str = "standard"
    max_x_mm: float = 0
    max_y_mm: float = 0
    max_z_mm: float = 0
    conductor: str = "Copper"
    substrate: str = "FR4"
    epsilon_r: float = 4.3
    tan_delta: float = 0.02
    substrate_height_mm: float = 1.6
    copper_thickness_mm: float = 0.035

    @property
    def band(self):
        half = self.bandwidth_mhz / 2000
        return round(self.frequency_ghz - half, 6), round(self.frequency_ghz + half, 6)

    def validate(self, library=False):
        if self.conductor not in METALS:
            raise ValueError("Invalid metal")
        for key, value in asdict(self).items():
            if isinstance(getattr(Requirements, key), str):
                if not isinstance(value, str) or not value.strip():
                    raise ValueError(key)
            elif type(value) not in (float, int) or not math.isfinite(value):
                raise ValueError(key)
        if (
            not (0.0001 if library else 0.01)
            <= self.frequency_ghz
            <= (1000 if library else 100)
            or not 0 < self.band[0] < self.frequency_ghz < self.band[1]
        ):
            raise ValueError("Kiểm tra tần số thiết kế và 0 < Fmin < f₀ < Fmax.")
        if self.s11_db >= 0 or min(self.max_x_mm, self.max_y_mm, self.max_z_mm) < 0:
            raise ValueError("S11 phải âm. Giới hạn kích thước phải ≥ 0.")
        if not (
            (self.epsilon_r > 1 or (library and self.epsilon_r == 1))
            and 0 <= self.tan_delta <= 1
            and min(self.substrate_height_mm, self.copper_thickness_mm) > 0
        ):
            raise ValueError("Kiểm tra εr, tanδ và độ dày vật liệu.")
        if (
            self.pattern not in ("auto", "directional", "broadside", "endfire", "omni")
            or self.construction not in ("auto", "pcb", "rod")
            or self.ground not in ("auto", "yes", "no")
            or self.priority not in ("standard", "compact", "low")
        ):
            raise ValueError("Bộ lọc không hợp lệ.")


def envelope(k, d):
    if k in ("rectangular", "circular"):
        from preview.patch_geometry import geometry_bounds

        b = geometry_bounds(REGISTRY.get(k).preview(d))
        return tuple(b[i + 1] - b[i] for i in (0, 2, 4))
    if k == "pdf_planar":
        return (
            d["board_x_mm"],
            d["board_y_mm"],
            d["substrate_height_mm"]
            + (1 + int(d["full_ground"])) * d["copper_thickness_mm"],
        )
    if "segments_per_arm" in d:
        return d["span_x_mm"], d["span_y_mm"], d["thickness_mm"]
    if "slot_width_mm" in d:
        return (
            d["ground_length_mm"],
            d["ground_width_mm"],
            d["substrate_height_mm"] + 2 * d["copper_thickness_mm"],
        )
    diameter = 2 * d["radius_mm"]
    if "total_length_mm" in d:
        return tuple(
            d["total_length_mm"] if axis == d["axis"] else diameter for axis in "XYZ"
        )
    if "ground_shape" in d:
        xy = (
            (2 * d["ground_radius_mm"],) * 2
            if d["ground_shape"] == "circular"
            else (d["ground_length_mm"], d["ground_width_mm"])
        )
        return (*xy, d["tip_height_mm"] + d["ground_thickness_mm"])
    return (
        d["array_span_mm"] + diameter,
        diameter,
        max(d["reflector_mm"], d["driven_mm"], d["director_mm"]),
    )


def candidate(r, k, directors):
    pattern, form, ground, note = FAMILIES[k]
    p = dict(frequency_ghz=r.frequency_ghz)
    if form == "pcb":
        p.update(
            conductor=r.conductor,
            epsilon_r=r.epsilon_r,
            tan_delta=r.tan_delta,
            substrate_height_mm=r.substrate_height_mm,
            copper_thickness_mm=r.copper_thickness_mm,
        )
    else:
        wave = 299.792458 / r.frequency_ghz
        p.update(radius_mm=0.004 * wave, gap_mm=0.008 * wave, material=r.conductor)
        if k == "monopole":
            p.update(
                ground_length_mm=wave / 2,
                ground_width_mm=wave / 2,
                ground_thickness_mm=0.005 * wave,
            )
        if k == "yagi":
            p.update(directors=directors)
            note += f" Dùng {directors} thanh dẫn hướng."
    rec = DesignManager.create_design(k, p, material_name=r.substrate)
    d = rec["calculated_dimensions"]
    xyz = envelope(k, d)
    errors = []
    if r.pattern not in ("auto", pattern) and not (
        r.pattern == "directional" and pattern != "omni"
    ):
        errors.append("khác hướng bức xạ")
    if r.construction not in ("auto", form):
        errors.append("khác kết cấu")
    if r.ground not in ("auto", "yes" if ground else "no"):
        errors.append("khác yêu cầu mặt đất")
    for axis, size, limit in zip("XYZ", xyz, (r.max_x_mm, r.max_y_mm, r.max_z_mm)):
        if limit and size > limit + 1e-9:
            errors.append(f"{axis} {size:.6f} > {limit:g} mm")
    plan(k, d, *r.band)
    return dict(kind=k, design=rec, size_mm=xyz, note=note, errors=errors)


def recommend(r):
    r.validate()
    high = r.gain_dbi >= 8
    order = (
        ["yagi", "rectangular", "circular", "dipole", "monopole"]
        if high
        else (
            ["dipole", "monopole", "rectangular", "circular", "yagi"]
            if r.gain_dbi <= 3
            else list(FAMILIES)
        )
    )
    rows = []
    for k in order:
        count = (5 if r.gain_dbi >= 11 else 3 if high else 1) if k == "yagi" else 1
        try:
            row = candidate(r, k, count)
            while count > 1 and r.max_x_mm and row["size_mm"][0] > r.max_x_mm:
                count -= 1
                row = candidate(r, k, count)
                row["note"] += " Đã giảm số thanh để thu ngắn dàn theo X."
        except (ValueError, ArithmeticError) as e:
            row = dict(
                kind=k, design=None, size_mm=None, errors=[str(e)], note=FAMILIES[k][-1]
            )
        rows.append(row)

    def rank(row):
        xyz = row["size_mm"] or (math.inf,) * 3
        metric = {"compact": max(xyz), "low": xyz[2], "standard": 0}[r.priority]
        return bool(row["errors"]), metric, order.index(row["kind"])

    rows.sort(key=rank)
    rule = {
        "compact": "Ưu tiên cạnh lớn nhất ngắn nhất.",
        "low": "Ưu tiên chiều cao Z thấp nhất.",
        "standard": "Ưu tiên theo mục tiêu gain.",
    }[r.priority]
    rule += " Thứ tự khi cùng ưu tiên: " + " → ".join(order)
    return dict(
        requirements=asdict(r),
        band_ghz=r.band,
        port_ohm=50,
        rule=rule,
        recommended=None if rows[0]["errors"] else rows[0]["kind"],
        candidates=rows,
    )


def save_bundle(root, report, index=0):
    row = report["candidates"][index]
    if row["errors"] or not row["design"]:
        raise ValueError("Phương án không phù hợp.")
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=root) as temp:
        folder = Path(temp)
        DesignManager.save_design(folder / "design.json", row["design"])
        data = dict(report, selected=row["kind"], verification="pending")
        (folder / "selection.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8"
        )
        dest = root / ("Auto_" + row["kind"] + "_" + folder.name)
        folder.rename(dest)
    return dest / "design.json"
