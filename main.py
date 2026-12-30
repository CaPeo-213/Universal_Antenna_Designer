"""Universal Antenna Designer. CST is only contacted on explicit user action."""

import sys

from PySide6.QtWidgets import QApplication

from core.config import ROOT_DIR, VERSION, ensure_project_dir, load_yaml
from core.logging_setup import configure_logging
from cst_engine.cst_connection import CSTConnection
from cst_engine.cst_controller import CSTController
from cst_engine.vba_engine import VBAEngine
from gui.dashboard import Dashboard


def create_window(config=None, *, watch_files=True):
    cfg = load_yaml("cst_config.yaml") if config is None else config
    connection = CSTConnection(cfg["cst_install_dir"], cfg["python_api_paths"])
    controller = CSTController(connection)
    project_dir = ensure_project_dir(cfg)
    from simulation.telemetry import resource_dir
    controller.resource_root = resource_dir(project_dir)
    return Dashboard(
        connection,
        controller,
        VBAEngine(controller),
        project_dir,
        watch_files=watch_files,
    )


def main():
    app = QApplication(sys.argv)
    from gui.vi_qt import install
    install(app)
    app.setApplicationName("Universal Antenna Designer")
    app.setApplicationVersion(VERSION)
    configure_logging(ROOT_DIR)
    window = create_window()
    window.showMaximized()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
