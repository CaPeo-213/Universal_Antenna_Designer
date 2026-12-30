import importlib
import logging
import sys
import time
from pathlib import Path

logger = logging.getLogger("UAD.CST")


class CSTConnection:
    def __init__(self, install_dir, api_paths=None):

        self.install_dir = Path(install_dir)

        self.api_paths = api_paths or []

        self.interface = None

        self.design_environment = None

        self.connected = False
        self.owned_pid = None

    # --------------------------------
    # DETECT CST PYTHON API
    # --------------------------------

    def detect_api(self):

        if not self.install_dir.exists():
            raise FileNotFoundError("CST installation directory not found")

        for api_path in self.api_paths:
            path = Path(api_path)

            if not path.exists():
                continue

            if str(path) not in sys.path:
                sys.path.insert(0, str(path))

            try:
                self.interface = importlib.import_module("cst.interface")

                logger.info("CST API found: %s", path)

                return True

            except Exception as error:
                logger.warning("API import failed at %s: %s", path, error)

        raise ImportError(
            "Cannot find CST Python API. Check python_api_paths in cst_config.yaml"
        )

    # --------------------------------
    # CONNECT CST
    # --------------------------------

    def _running(self):
        """A missing/failed enumeration is unknown, not an empty list."""
        try:
            values = self.interface.running_design_environments()
            if not isinstance(values, (list, tuple, set)) or any(type(v) is not int or v <= 0 for v in values):
                return None
            return set(values)
        except Exception:
            return None

    @staticmethod
    def _pid(env):
        try:
            value = env.pid
            value = value() if callable(value) else value
            return value if type(value) is int and value > 0 else None
        except Exception:
            return None

    @staticmethod
    def _projects(env):
        for name in ("list_open_projects", "get_open_projects"):
            try:
                value = getattr(env, name)()
                if isinstance(value, (list, tuple)):
                    return value
            except Exception:
                pass
        return None

    def connect(self):

        if self.connected and self.design_environment is not None:
            return True
        if self.interface is None:
            self.detect_api()

        try:
            before = self._running()
            self.design_environment = self.interface.DesignEnvironment()
            pid = self._pid(self.design_environment)
            after = self._running()
            self.owned_pid = pid if before is not None and after is not None and pid in after and pid not in before else None
            self.connected = True

            logger.info("CST DesignEnvironment initialized")

            return True

        except Exception as error:
            self.connected = False
            self.owned_pid = None

            logger.exception("CST connection failed")

            raise RuntimeError(f"CST connection failed: {error}")

    def release_idle(self, timeout=5.0):
        """Close ONLY a positively identified, empty DE created by this connection.

        If ownership, open-project enumeration or close method is unknown, retain
        the session. A failed/unfinished close is an error; never force-kill.
        """
        env = self.design_environment
        pid = self.owned_pid
        if not self.connected or env is None:
            return dict(status="not-connected", pid=None)
        if pid is None or self._pid(env) != pid:
            return dict(status="retained", pid=self._pid(env), reason="Không xác minh được quyền sở hữu phiên CST.")
        running = self._running()
        if running is None or pid not in running:
            return dict(status="retained", pid=pid, reason="Không xác minh được PID CST.")
        projects = self._projects(env)
        if projects is None or projects:
            return dict(status="retained", pid=pid, reason="CST có dự án mở hoặc không đọc được danh sách dự án.")
        close = getattr(env, "close", None)
        if not callable(close):
            return dict(status="retained", pid=pid, reason="API không có DesignEnvironment.close().")
        try:
            if close() is False:
                raise RuntimeError("DesignEnvironment.close() returned False")
        except Exception as exc:
            raise RuntimeError(f"Không đóng được phiên CST do UAD tạo (PID {pid}): {exc}. Chưa chạy batch mới.") from exc
        deadline = time.monotonic() + timeout
        while True:
            remaining = self._running()
            if remaining is not None and pid not in remaining:
                self.disconnect()
                return dict(status="closed", pid=pid)
            if time.monotonic() >= deadline:
                raise RuntimeError(f"Chưa xác nhận CST PID {pid} đã thoát. Không khởi chạy batch chồng chéo; kiểm tra CST.")
            time.sleep(.1)

    # --------------------------------
    # DISCONNECT LOCAL REFERENCE
    # --------------------------------

    def disconnect(self):

        self.design_environment = None

        self.connected = False
        self.owned_pid = None

        logger.info("CST connection reference released")
