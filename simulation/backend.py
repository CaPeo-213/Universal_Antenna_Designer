"""Shared numerical backend. Never treat a CUDA request as proof of GPU execution."""
from dataclasses import dataclass
from functools import wraps
import logging
from typing import Optional
import numpy as np

LOG = logging.getLogger("UAD.Compute")
MODES = ("cpu", "auto", "gpu")


@dataclass(frozen=True)
class Policy:
    mode: str = "cpu"
    device: int = 0

    def __post_init__(self):
        if self.mode not in MODES or type(self.device) is not int or not 0 <= self.device <= 15:
            raise ValueError("Chế độ tính toán hoặc chỉ số GPU không hợp lệ.")


@dataclass(frozen=True)
class Status:
    operation: str
    requested: str
    backend: str
    detail: str = ""


_policy = Policy()
_last: Optional[Status] = None
_cache = {}


def configure(mode="cpu", device=0):
    global _policy, _last
    _policy = Policy(mode, device)
    _cache.clear()
    _last = None
    return _policy


def policy():
    return _policy


def last_status():
    return _last


def probe(device=0, refresh=False):
    """Verify CUDA allocation, a kernel and synchronization; cache the outcome."""
    if refresh:
        _cache.pop(device, None)
    if device not in _cache:
        try:
            import cupy as cp
            n = cp.cuda.runtime.getDeviceCount()
            if not 0 <= device < n:
                raise RuntimeError(f"GPU {device} không tồn tại (CUDA thấy {n} GPU).")
            with cp.cuda.Device(device):
                result = cp.asnumpy(cp.arange(8, dtype=cp.float64) ** 2)
                if not np.array_equal(result, np.arange(8, dtype=float) ** 2):
                    raise RuntimeError("CUDA sanity check thất bại.")
                cp.cuda.get_current_stream().synchronize()
                prop = cp.cuda.runtime.getDeviceProperties(device)
                name = prop["name"]
                if isinstance(name, bytes):
                    name = name.decode(errors="replace")
                free, total = cp.cuda.runtime.memGetInfo()
            _cache[device] = (cp, f"{name} • VRAM {free/2**30:.2f}/{total/2**30:.2f} GiB")
        except Exception as exc:
            _cache[device] = (None, f"{type(exc).__name__}: {exc}")
    return _cache[device]


def _cpu_result(value, xp):
    if isinstance(value, tuple):
        return tuple(_cpu_result(v, xp) for v in value)
    if isinstance(value, list):
        return [_cpu_result(v, xp) for v in value]
    if isinstance(value, dict):
        return {k: _cpu_result(v, xp) for k, v in value.items()}
    if isinstance(value, xp.ndarray):
        return xp.asnumpy(value)
    return value


def accelerated(operation):
    """Numerical kernels receive xp; callers always receive NumPy results.

    Auto may fall back only if CUDA preflight fails, never after a kernel error.
    Strict GPU mode raises when CUDA cannot execute. CPU computations remain
    deterministic and do not import CuPy.
    """
    def decorate(kernel):
        @wraps(kernel)
        def call(*args, **kwargs):
            global _last
            p = _policy
            xp, detail = np, ""
            if p.mode != "cpu":
                cp, detail = probe(p.device)
                if cp is not None:
                    try:
                        with cp.cuda.Device(p.device):
                            result = _cpu_result(kernel(*args, xp=cp, **kwargs), cp)
                            cp.cuda.get_current_stream().synchronize()
                    except Exception as exc:
                        _last = Status(operation, p.mode, "error", str(exc))
                        LOG.error("%s: CUDA failed: %s", operation, exc)
                        raise
                    _last = Status(operation, p.mode, "CUDA", detail)
                    LOG.debug("%s: CUDA %s", operation, detail)
                    return result
                if p.mode == "gpu":
                    _last = Status(operation, p.mode, "error", detail)
                    raise RuntimeError("CUDA không khả dụng: " + detail)
                LOG.warning("%s: CPU fallback: %s", operation, detail)
            try:
                result = kernel(*args, xp=xp, **kwargs)
            except Exception as exc:
                _last = Status(operation, p.mode, "error", str(exc))
                raise
            _last = Status(operation, p.mode, "CPU", detail)
            return result
        return call
    return decorate


def tile_length(xp, total, bytes_per_item, cap=16384):
    """Size a temporary CUDA tile for up to 1/8 of free memory or 64 MiB."""
    budget = 32 << 20
    try:
        free, _ = xp.cuda.runtime.memGetInfo()
        if type(free) is int and free >= 0:
            budget = min(64 << 20, free // 8)
    except (AttributeError, TypeError, ValueError, RuntimeError):
        pass
    return max(1, min(total, cap, budget // max(1, bytes_per_item)))
