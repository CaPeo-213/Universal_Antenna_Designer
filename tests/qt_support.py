"""Qt lifecycle for UI tests. Never change the desktop app's platform or logging."""

import os
import sys
from pathlib import Path


def configure_platform(env, platform, font_dir):
    # Use Windows' own font engine on desktop Windows. Respect explicit CI choices.
    env.setdefault("QT_QPA_PLATFORM", "windows" if platform == "win32" else "offscreen")
    if env["QT_QPA_PLATFORM"].split(":")[0] == "offscreen" and font_dir.is_dir():
        env.setdefault("QT_QPA_FONTDIR", str(font_dir))


def application():
    from matplotlib import get_data_path

    configure_platform(
        os.environ, sys.platform, Path(get_data_path()) / "fonts" / "ttf"
    )
    from PySide6.QtWidgets import QApplication

    return QApplication.instance() or QApplication([])


def create_test_window(config):
    from main import create_window

    return create_window(config, watch_files=False)


def dispose_window(window):
    from PySide6.QtCore import QCoreApplication, QEvent

    window.clock.stop()
    window.close()
    window.deleteLater()
    # processEvents() alone may leave deferred deletes queued without app.exec().
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    QCoreApplication.processEvents()
