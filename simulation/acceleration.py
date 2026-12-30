"""CST 2024 GPU Computing Guide, section 5.2, Windows transient batch mode."""

import json
import subprocess
from datetime import datetime
from pathlib import Path


def gpu_command(directory, project, count):
    if type(count) is not int or not 1 <= count <= 16:
        raise ValueError("Select 1 to 16 GPU devices")
    exe = Path(directory).resolve() / "CST Design Environment.exe"
    path = Path(project).resolve()
    if not exe.is_file():
        raise FileNotFoundError(
            f"CST executable missing: {exe}. Check config/cst_config.yaml."
        )
    if not path.is_file() or path.suffix.lower() != ".cst":
        raise FileNotFoundError(str(path))
    return [str(exe), "-m", "-r", f"-withgpu={count}", str(path)]


def session_gpu_code(count):
    """CST Solver VBA settings; verify in local CST 2024 History/Acceleration."""
    if type(count) is not int or not 1 <= count <= 16:
        raise ValueError("Select 1 to 16 GPU devices")
    return (
        'With Solver\n'
        '    .HardwareAcceleration "True"\n'
        f'    .MaximumNumberOfGPUs "{count}"\n'
        'End With'
    )


def port1_code():
    """One excitation: keep both ports, compute S11/S21 only."""
    return ('With Solver\n'
            '    .CalculationType "TD-S"\n'
            '    .StimulationPort "1"\n'
            '    .StimulationMode "1"\n'
            'End With')


def configure_session_gpu(controller, count):
    code = session_gpu_code(count)
    if controller.execute_vba("UAD | GPU in current CST session", code) is False:
        raise RuntimeError("CST từ chối thiết lập GPU cùng phiên. Kiểm tra Acceleration/History hoặc chọn Batch.")
    return code


def ensure_connected(controller):
    # Workers reconnect after releasing their idle frontend for a batch.
    if controller.connection.connected is False:
        controller.connection.connect()


def release_frontend(controller):
    if not callable(getattr(type(controller.connection), "release_idle", None)):
        return None
    if controller.project is not None:
        raise RuntimeError("Không đóng phiên khi dự án UAD còn mở.")
    result = controller.connection.release_idle()
    print("CST frontend • " + result["status"] + (" • " + result["reason"] if result.get("reason") else ""), flush=True)
    return result


def shutdown_worker(controller):
    """Close the worker's project and idle DE only when safe; never kill external CST."""
    if controller is None:
        return
    try:
        if controller.project is not None:
            controller.close_project(save=False)
        release_frontend(controller)
    finally:
        controller.connection.disconnect()


def append_event(path, status, **data):
    with Path(path).open("a", encoding="utf8") as out:
        out.write(json.dumps(dict(time=datetime.now().astimezone().isoformat(), status=status,
                                  **data), ensure_ascii=False, allow_nan=False) + "\n")


class Batch:
    def __init__(self, run, count):
        self.run = run
        self.count = count
        c = run.controller
        if (
            run.state != "submitted"
            or run.project is None
            or c.project is not run.project
            or not c.project_path
            or Path(c.project_path).resolve() != run.path
        ):
            raise RuntimeError("Prepare and review the same project first")
        if not callable(getattr(c.project, "close", None)):
            raise RuntimeError("Cannot release this CST project for batch mode.")
        self.args = gpu_command(c.connection.install_dir, run.path, count)
        self.log = run.path.with_suffix(".gpu.jsonl")
        self.process = None
        self.telemetry = None
        self.frontend = None

    def event(self, status, **data):
        with self.log.open("a", encoding="utf-8") as out:
            out.write(
                json.dumps(
                    dict(
                        time=datetime.now().astimezone().isoformat(),
                        status=status,
                        **data,
                    ),
                    ensure_ascii=False,
                )
                + "\n"
            )

    def launch(self):
        r = self.run
        c = r.controller
        if (
            self.process
            or r.state != "submitted"
            or c.project is not r.project
            or not c.project_path
            or Path(c.project_path).resolve() != r.path
        ):
            raise RuntimeError("Active project changed or job already launched")
        self.event("requested", argv=self.args, gpu_verified=False)
        try:
            if c.save_project() is False:
                raise RuntimeError("Project save failed")
            if c.project is not r.project or r.project.close() is False:
                raise RuntimeError("CST did not release the project")
            c.project = None
            c.project_path = None
            r.project = None
            r.state = "gpu launching"
            self.frontend = release_frontend(c)
            if self.frontend is not None:
                self.event("frontend", frontend=self.frontend, gpu_verified=False)
            from simulation.telemetry import span_for
            self.telemetry = span_for(c, "CST GPU batch", r.path, "batch", self.count)
            self.process = subprocess.Popen(
                self.args, shell=False, cwd=str(r.path.parent), stdin=subprocess.DEVNULL
            )
        except Exception as exc:
            if self.telemetry:
                self.telemetry.finish("failed", detail=str(exc))
            r.state = "gpu error"
            self.event("error", detail=str(exc))
            raise
        r.state = "gpu launched"
        self.telemetry.pid(self.process.pid)
        return self.process.pid

    def complete_telemetry(self, code):
        if self.telemetry:
            self.telemetry.finish("returned" if code == 0 else "failed", code,
                                  "CST batch exited; verify convergence and solver log.")

    def wait(self):
        """Wait in a worker, never in a dashboard GUI callback."""
        if self.process is None:
            raise RuntimeError("GPU batch chưa được khởi chạy.")
        rc = self.process.wait()
        self.complete_telemetry(rc)
        self.event("exited", returncode=rc, gpu_verified=False)
        self.run.state = "gpu process exited" if rc == 0 else "gpu error"
        if rc:
            raise RuntimeError(
                f"CST GPU batch exited with code {rc}. Check solver log and license."
            )
        return rc
