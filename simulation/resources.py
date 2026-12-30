"""Read-only host telemetry and a transparent memory planning heuristic."""
import csv
import io
import math
import os
from dataclasses import dataclass, asdict
from pathlib import Path
import shutil
import subprocess
import time
import json

GIB = 1024 ** 3


@dataclass(frozen=True)
class GPU:
    index: int
    name: str
    utilization: object = None
    used_mib: object = None
    total_mib: object = None
    temp_c: object = None

    @property
    def free_gib(self):
        if self.used_mib is None or self.total_mib is None:
            return None
        return max(0, self.total_mib - self.used_mib) / 1024


@dataclass(frozen=True)
class Process:
    pid: int
    name: str
    kind: str
    rss_gib: object
    status: str


@dataclass(frozen=True)
class Snapshot:
    timestamp: float
    cpu_pct: object
    ram_total_gib: object
    ram_available_gib: object
    ram_pct: object
    cpu_temp_c: object
    gpus: tuple
    processes: tuple
    host_error: str = ""
    gpu_error: str = ""

    def to_dict(self):
        return asdict(self)


def number(value, lower=0, upper=math.inf):
    try:
        x = float(str(value).strip())
    except (ValueError, TypeError):
        return None
    return x if math.isfinite(x) and lower <= x <= upper else None


def parse_nvidia_smi(output):
    """CSV is emitted by nvidia-smi with nounits; unsupported values aren't zero."""
    result = []
    for row in csv.reader(io.StringIO(output)):
        if len(row) != 6:
            continue
        idx = number(row[0], 0, 1024)
        if idx is None or idx != int(idx):
            continue
        used, total = number(row[3]), number(row[4])
        if total == 0 or (used is not None and total is not None and used > total):
            used = total = None
        result.append(GPU(int(idx), row[1].strip(), number(row[2], 0, 100),
                          used, total, number(row[5], -40, 150)))
    if not result:
        raise ValueError("nvidia-smi không trả hàng GPU hợp lệ.")
    return tuple(result)


def nvidia_smi_path():
    exe = shutil.which("nvidia-smi")
    if exe:
        return exe
    if os.name == "nt":
        for path in (Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "nvidia-smi.exe",
                     Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "NVIDIA Corporation" / "NVSMI" / "nvidia-smi.exe"):
            if path.is_file():
                return str(path)
    return None


def query_gpus():
    exe = nvidia_smi_path()
    if not exe:
        return (), "Không tìm thấy nvidia-smi (cần driver NVIDIA)."
    try:
        out = subprocess.run(
            [exe, "--query-gpu=index,name,utilization.gpu,memory.used,memory.total,temperature.gpu",
             "--format=csv,noheader,nounits"],
            capture_output=True, encoding="utf-8", errors="replace",
            timeout=3, check=True, shell=False,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        return parse_nvidia_smi(out.stdout), ""
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return (), f"nvidia-smi: {exc}"


WORKERS = {"simulation.opt_worker", "simulation.filter_tune", "simulation.sweep", "tools.benchmark_compute"}


def process_kind(name, cmdline, executable="", install_dir=None):
    name = (name or "").casefold()
    if name.startswith("cst") or name in ("designenvironment.exe", "designenvironment"):
        return "CST (nhận dạng theo tên)"
    # Recognize solver executables below the configured CST installation.
    if executable and install_dir:
        try:
            Path(executable).resolve().relative_to(Path(install_dir).resolve())
            return "CST (thư mục cài đặt)"
        except (OSError, ValueError):
            pass
    if name.startswith(("python", "py.exe")):
        args = cmdline or []
        if any(args[i] == "-m" and args[i + 1] in WORKERS for i in range(len(args) - 1)):
            return "UAD worker"
    return None


def collect(install_dir=None):
    cpu = total = available = pct = temp = None
    processes = []
    host_error = ""
    try:
        import psutil
        cpu = number(psutil.cpu_percent(interval=0.12), 0, 100)
        vm = psutil.virtual_memory()
        total, available, pct = vm.total / GIB, vm.available / GIB, vm.percent
        # Windows often doesn't expose CPU temperatures through psutil.
        try:
            sensors = getattr(psutil, "sensors_temperatures", lambda: {})()
            readings = [number(x.current, -40, 150) for key, group in sensors.items()
                        if key.casefold() in ("coretemp", "k10temp", "cpu_thermal", "zenpower")
                        for x in group]
            temp = max((x for x in readings if x is not None), default=None)
        except (OSError, AttributeError):
            pass
        for item in psutil.process_iter(["pid", "name", "cmdline", "exe", "memory_info", "status"], ad_value=None):
            try:
                info = item.info
                kind = process_kind(info.get("name"), info.get("cmdline"), info.get("exe"), install_dir)
                if kind:
                    rss = info.get("memory_info")
                    processes.append(Process(int(info["pid"]), info.get("name") or "?", kind,
                                             rss.rss / GIB if rss else None, info.get("status") or "?"))
            except (psutil.Error, OSError, ValueError):
                continue
    except (ImportError, OSError, RuntimeError) as exc:
        host_error = f"Không đọc được CPU/RAM: {exc}"
    gpus, gpu_error = query_gpus()
    return Snapshot(time.time(), cpu, total, available, pct, temp,
                    gpus, tuple(sorted(processes, key=lambda x: x.pid)), host_error, gpu_error)


def read_mesh_cells(path):
    raw = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if raw.get("accepted") is not True or not raw.get("attempts"):
        raise ValueError("mesh.json chưa có mesh được chấp nhận.")
    n = raw["attempts"][-1]["mesh_cells"]
    if type(n) is not int or not 1 <= n <= 10**12:
        raise ValueError("Số mesh cells không hợp lệ.")
    return n


def estimate(cells, low_bytes=96, high_bytes=256, overhead_gib=0.5):
    """Planning scenarios only, NOT a CST solver memory formula."""
    if (type(cells) is not int or not 1 <= cells <= 10**12
            or not 1 <= low_bytes <= high_bytes <= 65536
            or not math.isfinite(overhead_gib) or not 0 <= overhead_gib <= 1024):
        raise ValueError("Nhập số ô, số byte/ô và overhead hợp lệ.")
    return (cells * low_bytes / GIB + overhead_gib,
            cells * high_bytes / GIB + overhead_gib)


def guard(snapshot, gpu_count, min_ram=2.0, min_vram=4.0, now=None, max_age=8.0):
    """Return human-readable reason to pause; don't guess missing readings."""
    now = time.time() if now is None else now
    if snapshot is None or not 0 <= now - snapshot.timestamp <= max_age:
        return "Đang chờ mẫu tài nguyên mới."
    if snapshot.ram_available_gib is None:
        return "Không xác định được RAM trống."
    if snapshot.ram_available_gib < min_ram:
        return f"RAM trống {snapshot.ram_available_gib:.2f} GiB < {min_ram:.2f} GiB."
    if gpu_count:
        suitable = [g for g in snapshot.gpus if g.free_gib is not None and g.free_gib >= min_vram]
        if len(suitable) < gpu_count:
            return f"Chưa thấy đủ {gpu_count} GPU có ít nhất {min_vram:.2f} GiB VRAM trống."
    return ""


def warnings(snapshot, min_ram=2.0, min_vram=4.0):
    notes = []
    if snapshot.host_error:
        notes.append(snapshot.host_error)
    if snapshot.ram_available_gib is not None and snapshot.ram_available_gib < min_ram:
        notes.append(f"RAM trống dưới {min_ram:g} GiB")
    if snapshot.cpu_temp_c is not None and snapshot.cpu_temp_c >= 90:
        notes.append("CPU ≥ 90°C (kiểm tra tản nhiệt)")
    for g in snapshot.gpus:
        if g.free_gib is not None and g.free_gib < min_vram:
            notes.append(f"GPU {g.index}: VRAM trống {g.free_gib:.2f} GiB < {min_vram:g} GiB")
        if g.temp_c is not None and g.temp_c >= 85:
            notes.append(f"GPU {g.index}: {g.temp_c:g}°C (kiểm tra tản nhiệt)")
    if snapshot.gpu_error:
        notes.append(snapshot.gpu_error)
    return notes
