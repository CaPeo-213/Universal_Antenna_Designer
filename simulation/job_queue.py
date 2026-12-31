"""Sequential saved-project CST batch queue, with persistent recovery state.

No force-kill, no implicit retries, no automatic launch after restarting UAD.
The UI holds a workspace QLockFile while this service is active.
"""
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import subprocess
import time
from uuid import uuid4

from simulation.acceleration import gpu_command
from simulation.telemetry import Span, Ledger

ACTIVE = {"launching", "running"}
TERMINAL = {"returned", "failed", "cancelled", "unresolved", "acknowledged"}


def identity(path):
    stat = Path(path).stat()
    return (stat.st_size, stat.st_mtime_ns)


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def project_path(path):
    p = Path(path).resolve(strict=True)
    if not p.is_file() or p.suffix.lower() != ".cst":
        raise ValueError("Chọn file .cst đã lưu.")
    return p


def batch_command(directory, path, gpu_count):
    if type(gpu_count) is not int or not 0 <= gpu_count <= 16:
        raise ValueError("Số GPU phải từ 0 đến 16.")
    # Same official CST transient switches as the existing v1.6.0 path.
    argv = gpu_command(directory, path, gpu_count or 1)
    if not gpu_count:
        argv.pop(3)
    return argv


@dataclass
class Job:
    id: str
    path: str
    gpu_count: int
    size: int
    mtime_ns: int
    status: str = "queued"
    pair: str = ""
    fingerprint: str = ""
    pid: object = None
    elapsed: object = None
    exit_code: object = None
    note: str = ""
    run_id: str = ""
    priority: int = 0


class Queue:
    def __init__(self, directory, install_dir, spawn=subprocess.Popen):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory / "queue.json"
        self.install_dir = Path(install_dir)
        self.spawn = spawn
        self.jobs = []
        self.active = self.process = self.span = self.stream = None
        self.enabled = False
        self.started = None
        if self.path.exists():
            record = json.loads(self.path.read_text(encoding="utf8"))
            if record.get("schema") != 1:
                raise ValueError("Định dạng hàng đợi không được hỗ trợ.")
            self.jobs = [Job(**j) for j in record["jobs"]]
            changed = False
            for job in self.jobs:
                if job.status in ACTIVE:
                    job.status = "unresolved"
                    job.note = "Phiên trước bị gián đoạn. Xác nhận thủ công sau khi kiểm tra CST/PID."
                    changed = True
            if changed:
                self.save()

    def save(self):
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"schema": 1, "jobs": [asdict(j) for j in self.jobs]},
                                  indent=2, ensure_ascii=False, allow_nan=False), encoding="utf8")
        tmp.replace(self.path)

    def _prepare(self, path, count, pair="", fingerprint=""):
        if self.enabled or self.active is not None:
            raise RuntimeError("Tạm dừng và chờ lượt hiện tại trước khi thêm dự án.")
        p = project_path(path)
        if type(count) is not int or not 0 <= count <= 16:
            raise ValueError("Số GPU không hợp lệ.")
        if any(j.status in {"queued", "launching", "running", "unresolved"}
               and (Path(j.path) == p or (Path(j.path).exists() and p.samefile(j.path)))
               for j in self.jobs):
            raise ValueError("Dự án đã ở trong hàng đợi hoặc chưa xác nhận trạng thái.")
        size, mtime = identity(p)
        return Job(uuid4().hex, str(p), count, size, mtime, pair=pair, fingerprint=fingerprint)

    def add(self, path, gpu_count):
        job = self._prepare(path, gpu_count)
        self.jobs.append(job)
        self.save()
        return job

    def add_pair(self, default_path, gpu_path, gpu_count=1):
        p, q = project_path(default_path), project_path(gpu_path)
        if p.samefile(q) or type(gpu_count) is not int or not 1 <= gpu_count <= 16:
            raise ValueError("Cần hai bản sao khác tên và ít nhất một GPU.")
        before_p, before_q = identity(p), identity(q)
        if before_p[0] != before_q[0]:
            raise ValueError("Hai .cst không giống nhau về kích thước.")
        fp = sha256(p)
        if fp != sha256(q) or before_p != identity(p) or before_q != identity(q):
            raise ValueError("Hai bản sao phải giống hệt byte và không đổi trong lúc kiểm tra.")
        pair = uuid4().hex[:12]
        a, b = self._prepare(p, 0, pair, fp), self._prepare(q, gpu_count, pair, fp)
        if (a.size, a.mtime_ns) != before_p or (b.size, b.mtime_ns) != before_q:
            raise ValueError("File thay đổi trong lúc lập hàng đợi.")
        self.jobs.extend([a, b])
        self.save()
        return pair

    def cancel(self, key):
        if self.enabled:
            raise RuntimeError("Tạm dừng hàng đợi trước khi sửa.")
        job = self.find(key)
        if job.status != "queued":
            raise ValueError("Chỉ hủy được lượt đang chờ, không phải solver đang chạy.")
        job.status = "cancelled"
        self.save()

    def move_up(self, key):
        if self.enabled:
            raise RuntimeError("Tạm dừng hàng đợi trước khi sửa.")
        job = self.find(key)
        if job.status != "queued":
            raise ValueError("Chỉ sắp xếp lượt đang chờ.")
        i = self.jobs.index(job)
        for k in range(i-1, -1, -1):
            if self.jobs[k].status == "queued":
                self.jobs[k], self.jobs[i] = self.jobs[i], self.jobs[k]
                self.save()
                return

    def acknowledge(self, key):
        job = self.find(key)
        if job.status != "unresolved":
            raise ValueError("Không phải lượt gián đoạn.")
        if job.pid:
            try:
                import psutil
                if psutil.pid_exists(job.pid):
                    raise RuntimeError("PID cũ còn tồn tại; kiểm tra trong Task Manager/CST.")
            except ImportError:
                raise RuntimeError("Cần psutil để kiểm tra PID.")
        if job.run_id:
            Ledger(self.directory).finish(job.run_id, "interrupted", None, detail="Recovered after manual review; duration unknown.")
        job.status = "acknowledged"
        job.note = "Người dùng xác nhận đã kiểm tra. Không tự chạy lại."
        self.save()

    def find(self, key):
        return next(j for j in self.jobs if j.id == key)

    def prioritize(self,key,level):
        job=self.find(key)
        if self.active or self.enabled or job.status!='queued' or type(level)!=int or level not in (-1,0,1):
            raise ValueError('Tạm dừng để đổi ưu tiên của lượt chờ.')
        job.priority=level
        self.save()

    def next(self):
        return max((j for j in self.jobs if j.status == "queued"),key=lambda j:j.priority,default=None)

    def start(self):
        if any(j.status == "unresolved" for j in self.jobs):
            raise RuntimeError("Cần xử lý lượt gián đoạn trước khi tiếp tục.")
        self.enabled = True

    def pause(self):
        self.enabled = False

    def tick(self, gate=lambda j: ""):
        """Poll one owned child, then launch at most one queued project."""
        if self.active is not None:
            rc = self.process.poll()
            if rc is None:
                return "Đang chạy: " + Path(self.active.path).name
            job = self.active
            job.elapsed = max(0, time.perf_counter() - self.started)
            job.exit_code = rc
            job.status = "returned" if rc == 0 else "failed"
            job.note = ("CST đã thoát; kiểm tra solver log và kết quả."
                        if rc == 0 else f"CST trả mã {rc}. Hàng đợi đã tạm dừng.")
            self.span.finish(job.status, rc, job.note)
            self.stream.close()
            self.active = self.process = self.span = self.stream = None
            if rc:
                self.enabled = False
            self.save()
            # Do not start the next job until another tick (fresh resource sample).
            return job.note
        if not self.enabled:
            return "Hàng đợi đang tạm dừng."
        job = self.next()
        if job is None:
            self.enabled = False
            return "Hết lượt đang chờ."
        reason = gate(job)
        if reason:
            return reason
        try:
            p = project_path(job.path)
            if identity(p) != (job.size, job.mtime_ns):
                raise RuntimeError("File đã thay đổi sau khi thêm. Thêm lại dự án sau khi kiểm tra.")
            if job.fingerprint and sha256(p) != job.fingerprint:
                raise RuntimeError("SHA-256 đã thay đổi; không thể so sánh công bằng.")
            args = batch_command(self.install_dir, p, job.gpu_count)
            job.status = "launching"
            self.save()  # crash before/after spawn is recoverable, never auto-rerun
            stream = (self.directory / (job.id + ".log")).open("xb")
            span = Span(self.directory, "queue", p, "batch", job.gpu_count, job.pair)
            try:
                job.run_id = span.key or ""
                self.save()
                started = time.perf_counter()
                process = self.spawn(args, cwd=str(p.parent), shell=False,
                                     stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT)
            except BaseException as exc:
                stream.close()
                span.finish("failed", detail=str(exc))
                raise
            self.active, self.process, self.stream, self.span, self.started = job, process, stream, span, started
            job.pid = process.pid
            job.status = "running"
            span.pid(job.pid)
            self.save()
            return f"Đang chạy {p.name} (PID {job.pid})"
        except Exception as exc:
            self.enabled = False
            # A launched child remains owned and must be polled even if persisting failed.
            if self.active is None:
                job.status = "failed"
                job.note = str(exc)
                self.save()
            return "Tạm dừng: " + str(exc)

    def comparisons(self):
        groups = {}
        for j in self.jobs:
            if j.pair:
                groups.setdefault(j.pair, []).append(j)
        result = []
        for pair, jobs in groups.items():
            a = next((j for j in jobs if not j.gpu_count), None)
            b = next((j for j in jobs if j.gpu_count), None)
            if (a and b and a.fingerprint and a.fingerprint == b.fingerprint
                    and a.status == b.status == "returned" and a.elapsed and b.elapsed):
                result.append((pair, a.elapsed, b.elapsed, a.elapsed / b.elapsed))
        return result
