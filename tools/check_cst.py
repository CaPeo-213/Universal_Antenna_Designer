"""Run with python -m tools.check_cst. Starts the configured CST API."""

from core.config import load_yaml
from cst_engine.cst_connection import CSTConnection


def main():
    cfg = load_yaml("cst_config.yaml")
    api = CSTConnection(cfg["cst_install_dir"], cfg["python_api_paths"])
    print("CST directory:", api.install_dir)
    api.detect_api()
    print("CST API:", api.interface.__file__)
    api.connect()
    print("CST DesignEnvironment:", api.design_environment)


if __name__ == "__main__":
    main()
