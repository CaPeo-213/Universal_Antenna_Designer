"""Wall-clock measurements of UAD phases; not GPU certification or solver-only timing."""
from contextlib import contextmanager
import json
import logging
from pathlib import Path
import time


LOG = logging.getLogger("UAD.Performance")


class Profile:
    def __init__(self, folder, mode, **metadata):
        self.folder = Path(folder)
        self.started = time.perf_counter()
        self.mode = mode
        self.metadata = metadata
        self.phases = {}
        self.status = "running"

    @contextmanager
    def phase(self, name):
        start = time.perf_counter()
        try:
            yield
        finally:
            self.phases[name] = round(self.phases.get(name, 0.0) + time.perf_counter() - start, 6)

    def __enter__(self):
        return self

    def __exit__(self, typ, exc, tb):
        self.status = "failed" if typ else "returned"
        record = dict(mode=self.mode, status=self.status, gpu_verified=False,
                      elapsed_s=round(time.perf_counter() - self.started, 6),
                      phases_s=self.phases, **self.metadata)
        try:
            path = self.folder / "performance.json"
            temp = path.with_suffix(".tmp")
            temp.write_text(json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf8")
            temp.replace(path)
        except Exception as err:
            LOG.warning("Cannot write phase timing: %s", err)
        return False


def mode(settings):
    return ("gpu-" + settings.gpu_mode) if settings.gpu else "api-default"
