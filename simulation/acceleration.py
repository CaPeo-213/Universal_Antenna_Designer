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
        self.event("requested", argv=self.args)
        try:
            if c.save_project() is False:
                raise RuntimeError("Project save failed")
            if c.project is not r.project or r.project.close() is False:
                raise RuntimeError("CST did not release the project")
            c.project = None
            c.project_path = None
            r.project = None
            r.state = "gpu launching"
            self.process = subprocess.Popen(
                self.args, shell=False, cwd=str(r.path.parent), stdin=subprocess.DEVNULL
            )
        except Exception as exc:
            r.state = "gpu error"
            self.event("error", detail=str(exc))
            raise
        r.state = "gpu launched"
        return self.process.pid
