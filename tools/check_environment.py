"""Read-only diagnostics for UAD. Run at the project root with python -m tools.check_environment."""

import os
import struct
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def requirements():
    for line in (
        (ROOT / "requirements.txt").read_text(encoding="utf-8-sig").splitlines()
    ):
        line = line.split("#", 1)[0].strip()
        if line:
            yield line.split("==", 1)


def main():
    print(
        "Python:",
        sys.executable,
        sys.version.split()[0],
        struct.calcsize("P") * 8,
        "bit",
        flush=True,
    )
    if sys.prefix == sys.base_prefix:
        print("WARNING: No virtual environment detected.")
    if sys.version_info[:2] != (3, 9) or struct.calcsize("P") != 8:
        print("WARNING: Target is CPython 3.9 x64.")
    errors = []
    for name, wanted in requirements():
        try:
            actual = version(name)
        except PackageNotFoundError:
            actual = "missing"
        print(name, actual, "OK" if wanted == actual else f"expected {wanted}")
        if wanted != actual:
            errors.append(name)
    if errors:
        print(
            "Synchronize the project environment: python -m pip install -r requirements.txt"
        )
        return 1
    if subprocess.run([sys.executable, "-m", "pip", "check"]).returncode:
        return 1
    print(
        "QT_QPA_PLATFORM:",
        os.environ.get("QT_QPA_PLATFORM", "system default"),
        flush=True,
    )
    script = """from tests.qt_support import application
from PySide6.QtPdf import QPdfDocument, QPdfSearchModel, QPdfBookmarkModel
from PySide6.QtGui import QFontDatabase
from docx import Document
import pymupdf
from reportlab.pdfgen.canvas import Canvas
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from antennas.catalog import REGISTRY
app=application()
fonts=QFontDatabase.families()
print('Qt backend:',app.platformName(),'| Font families:',len(fonts),'| Antennas:',len(REGISTRY.search()))
if not fonts:
    raise SystemExit('No fonts found')
"""
    result = subprocess.run([sys.executable, "-c", script], cwd=ROOT)
    if result.returncode:
        return 1
    print("Environment check passed. No CST session started.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
