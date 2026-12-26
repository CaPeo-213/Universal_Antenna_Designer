"""Control the initial hexahedral mesh before launching the time-domain solver."""

import math
from decimal import Decimal, InvalidOperation

from simulation.optimization import write_json

MIN_DENSITY = 6
MAX_DENSITY = 100
DEFAULT_START = 20


def density_code(density):
    if type(density) is not int or not MIN_DENSITY <= density <= MAX_DENSITY:
        raise ValueError("Mật độ lưới phải từ 6 đến 100 ô/λ.")
    return f"""With MeshSettings
    .SetMeshType "Hex"
    .Set "StepsPerWaveNear", "{density}"
    .Set "StepsPerWaveFar", "{density}"
End With"""


def measure(project, folder, index):
    output = (folder / f"cells_{index:02d}.txt").resolve()
    if output.exists() or any(c in str(output) for c in ('"', "\r", "\n")):
        raise ValueError("Invalid or stale mesh result path")
    code = f"""Sub Main()
    Dim n As Double
    Dim h As Integer
    Mesh.Update
    n = Mesh.GetNumberOfMeshCells
    h = FreeFile
    Open "{output}" For Output As #h
    Print #h, CStr(n)
    Close #h
End Sub"""
    output.with_suffix(".bas").write_text(code, encoding="utf8")
    if project.schematic.execute_vba_code(code) is False or not output.is_file():
        raise RuntimeError("CST không trả số mesh cells. Xem macro cells_*.bas.")
    try:
        value = Decimal(
            output.read_text(encoding="utf-8-sig").strip().replace(",", ".")
        )
        if (
            not value.is_finite()
            or not 1 <= value < 10**15
            or value != value.to_integral_value()
        ):
            raise ValueError("Số mesh cells không hợp lệ.")
        return int(value)
    except InvalidOperation as exc:
        raise ValueError("Không đọc được số mesh cells từ CST.") from exc


def prepare_mesh(controller, folder, settings):
    settings.validate()
    limit = settings.max_cells
    if not settings.cells_per_wave and not limit:
        return
    density = settings.cells_per_wave or DEFAULT_START
    attempts = []
    while True:
        code = density_code(density)
        if (
            controller.execute_vba(
                f"UAD | Hex mesh {density} cells per wavelength", code
            )
            is False
        ):
            raise RuntimeError("CST rejected mesh settings")
        count = measure(controller.project, folder, len(attempts) + 1)
        attempts.append(dict(cells_per_wave=density, mesh_cells=count, history=code))
        accepted = not limit or count <= limit
        write_json(
            folder / "mesh.json",
            dict(max_cells=limit, accepted=accepted, attempts=attempts),
        )
        print(f"Mesh • {count:,} ô • {density} ô/λ", flush=True)
        if accepted:
            controller.save_project()
            return
        if density == MIN_DENSITY:
            raise RuntimeError(
                f"Lưới {count:,} ô vượt mức {limit:,} ở {density} ô/λ. Chưa chạy solver. Tăng giới hạn hoặc sửa hình học."
            )
        # Cube-root scaling is only a proposal. Check every candidate in CST.
        estimate = math.floor(density * (limit / count) ** (1 / 3) * 0.98)
        density = max(MIN_DENSITY, min(density - 1, estimate))
