"""Persistent, cross-process CST run history (not a GPU certification)."""
import logging
import os
import sqlite3
import time
import uuid
from contextlib import contextmanager
from pathlib import Path

LOG = logging.getLogger("UAD.Telemetry")
ENV = "UAD_RESOURCE_DIR"


def resource_dir(project_dir):
    return Path(project_dir).resolve() / ".uad_compute"


class Ledger:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory / "runs.sqlite3"
        with self.connection() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS runs(
                id TEXT PRIMARY KEY, source TEXT NOT NULL, project TEXT NOT NULL,
                method TEXT NOT NULL, gpu_count INTEGER NOT NULL, status TEXT NOT NULL,
                start REAL NOT NULL, end REAL, elapsed REAL, pid INTEGER, exit_code INTEGER,
                detail TEXT NOT NULL DEFAULT '', pair TEXT NOT NULL DEFAULT '',
                gpu_verified INTEGER NOT NULL DEFAULT 0)""")

    @contextmanager
    def connection(self):
        db = sqlite3.connect(str(self.path), timeout=3)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    def begin(self, source, project, method, gpu_count, pid=None, pair=""):
        key = uuid.uuid4().hex
        with self.connection() as db:
            db.execute("INSERT INTO runs(id,source,project,method,gpu_count,status,start,pid,pair) VALUES(?,?,?,?,?,?,?,?,?)",
                       (key, source, str(project), method, gpu_count, "running", time.time(), pid, pair))
        return key

    def set_pid(self, key, pid):
        if type(pid) is int:
            with self.connection() as db:
                db.execute("UPDATE runs SET pid=? WHERE id=? AND status='running'", (pid, key))

    def finish(self, key, status, elapsed, exit_code=None, detail=""):
        if status not in ("returned", "failed", "interrupted"):
            raise ValueError(status)
        with self.connection() as db:
            db.execute("UPDATE runs SET status=?,end=?,elapsed=?,exit_code=?,detail=? WHERE id=? AND status='running'",
                       (status, time.time(), None if elapsed is None else max(0, elapsed), exit_code, str(detail), key))

    def rows(self, limit=1000):
        with self.connection() as db:
            return [dict(row) for row in db.execute("SELECT * FROM runs ORDER BY start DESC LIMIT ?", (int(limit),))]


class Span:
    def __init__(self, directory, source, project, method, gpu_count, pair=""):
        self.ledger = self.key = None
        self.started = time.perf_counter()
        if isinstance(directory, (str, Path)):
            try:
                self.ledger = Ledger(directory)
                self.key = self.ledger.begin(source, project, method, gpu_count, pair=pair)
            except Exception as exc:
                LOG.warning("Không ghi được telemetry: %s", exc)

    def pid(self, value):
        if self.key:
            try:
                self.ledger.set_pid(self.key, value)
            except Exception as exc:
                LOG.warning("Telemetry PID: %s", exc)

    def finish(self, status, code=None, detail=""):
        if self.key:
            try:
                self.ledger.finish(self.key, status, time.perf_counter() - self.started, code, detail)
            except Exception as exc:
                LOG.warning("Telemetry finish: %s", exc)


def span_for(controller, source, project, method, gpu_count):
    root = getattr(controller, "resource_root", None)
    label = getattr(controller, "resource_source", None)
    return Span(root, label if isinstance(label, str) and label else source, project, method, gpu_count)


@contextmanager
def measured(controller, source, project, method="api-default", gpu_count=0):
    span = span_for(controller, source, project, method, gpu_count)
    try:
        yield
    except BaseException as exc:
        span.finish("failed", detail=str(exc))
        raise
    else:
        span.finish("returned")


def configure_worker(proc, root, source="worker"):
    """Only explicit subprocesses inherit the project's telemetry location."""
    if root is None:
        return
    from PySide6.QtCore import QProcessEnvironment
    env = QProcessEnvironment.systemEnvironment()
    env.insert(ENV, str(resource_dir(root)))
    env.insert("UAD_RESOURCE_SOURCE", source)
    proc.setProcessEnvironment(env)
