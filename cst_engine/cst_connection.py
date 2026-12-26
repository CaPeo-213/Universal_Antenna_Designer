import importlib
import logging
import sys
from pathlib import Path

logger = logging.getLogger("UAD.CST")


class CSTConnection:
    def __init__(self, install_dir, api_paths=None):

        self.install_dir = Path(install_dir)

        self.api_paths = api_paths or []

        self.interface = None

        self.design_environment = None

        self.connected = False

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

    def connect(self):

        if self.interface is None:
            self.detect_api()

        try:
            self.design_environment = self.interface.DesignEnvironment()

            self.connected = True

            logger.info("CST DesignEnvironment initialized")

            return True

        except Exception as error:
            self.connected = False

            logger.exception("CST connection failed")

            raise RuntimeError(f"CST connection failed: {error}")

    # --------------------------------
    # DISCONNECT LOCAL REFERENCE
    # --------------------------------

    def disconnect(self):

        self.design_environment = None

        self.connected = False

        logger.info("CST connection reference released")
