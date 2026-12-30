"""Compact Qt modelling ribbon. Original line artwork in a 32 unit grid."""
from core.vi import vi as _vi

from functools import lru_cache
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QPixmap, QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import (
    QTabWidget,
    QToolButton,
    QHBoxLayout,
    QWidget,
    QFrame,
    QLabel,
    QVBoxLayout,
)

PATHS = {
    "select": "M5 3L25 17L16 18L21 27L17 29L12 20L5 26Z",
    "box": "M3 5H29V27H3Z M8 11H16V21H8Z M20 17H25V23H20Z",
    "move": "M16 2V30M2 16H30M11 7L16 2L21 7M11 25L16 30L21 25M7 11L2 16L7 21M25 11L30 16L25 21",
    "rotate": "M6 13A11 11 0 1 1 9 25M6 5V13H14M14 16H18M16 14V18",
    "rect": "M4 7H28V25H4Z M2 5H6V9H2ZM26 23H30V27H26Z",
    "disk": "M28 16A12 12 0 1 1 4 16A12 12 0 1 1 28 16M13 16H19M16 13V19M16 16L24 8",
    "trace": "M3 24L24 3L29 8L8 29Z M3 24L8 29M24 3L29 8",
    "poly": "M4 25L6 9L16 3L29 13L23 26L15 19Z",
    "measure": "M2 23L23 2L30 9L9 30Z M7 18L11 22M12 13L15 16M17 8L21 12",
    "paste": "M8 6H4V29H25V6H21M10 3H20V9H10Z M10 14H20M10 19H20M10 24H17",
    "copy": "M11 11H27V29H11Z M6 22H4V3H20V6",
    "delete": "M6 9L8 28H24L26 9M3 8H29M12 8V4H20V8M13 13V23M19 13V23",
    "undo": "M11 5L3 13L11 21M3 13H19Q28 13 28 26",
    "redo": "M21 5L29 13L21 21M29 13H13Q4 13 4 26",
    "3D": "M3 9L16 2L29 9V23L16 30L3 23ZM3 9L16 16L29 9M16 16V30",
    "2D": "M3 5H29V27H3Z M8 10H24V22H8Z M13 10V17H19V10",
    "fit": "M3 12V3H12M20 3H29V12M3 20V29H12M20 29H29V20M9 9H23V23H9Z",
    "full": "M4 11V4H11M21 4H28V11M4 21V28H11M21 28H28V21M4 4L13 13M28 4L19 13M4 28L13 19M28 28L19 19",
    "union": "M3 4H20V12H29V28H12V20H3Z",
    "subtract": "M3 4H20V12H12V20H3Z M17 18H30",
    "intersect": "M3 4H20V20H3ZM12 12H29V28H12ZM12 12L20 20M12 20L20 12",
    "fillet": "M4 28V15Q4 4 15 4H28M17 17L9 9M15 17H20M17 15V20",
    "chamfer": "M4 28V15L15 4H28M12 24V17L18 11H27",
    "offset": "M3 3H29V29H3ZM9 9H23V23H9Z",
    "trim": "M8 3V29M24 3V29M3 20L29 10M14 5L19 10M19 5L14 10",
    "extend": "M4 3V29M28 3V29M5 20L28 10M21 8L28 10L25 17",
    "layers": "M2 10L16 3L30 10L16 17ZM2 16L16 23L30 16M2 22L16 29L30 22",
    "array": "M3 3H13V13H3ZM19 3H29V13H19ZM3 19H13V29H3ZM19 19H29V29H19Z",
    "angle": "M3 26H29M3 26L24 5M17 26Q17 19 13 16",
    "grid": "M3 3H29V29H3ZM3 12H29M3 21H29M12 3V29M21 3V29",
    "number": "M3 16H29M9 10L3 16L9 22M23 10L29 16L23 22M3 4V28M29 4V28",
    "apply": "M3 17L12 26L29 6",
}


@lru_cache(None)
def icon(name):
    color = {
        "delete": "#b43e34",
        "apply": "#008453",
        "rotate": "#b95c0a",
        "measure": "#b95c0a",
        "3D": "#006c92",
    }.get(name, "#146298")
    fill = (
        "#ffe1a1"
        if name in ("rect", "disk", "poly", "union", "trace", "3D", "2D")
        else "none"
    )
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="{PATHS[name]}" fill="{fill}" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg>'
    pix = QPixmap(64, 64)
    pix.fill(Qt.transparent)
    painter = QPainter(pix)
    QSvgRenderer(svg.encode()).render(painter)
    painter.end()
    return QIcon(pix)


def build(w):
    bar = QTabWidget()
    bar.setObjectName("ribbon")
    bar.setFixedHeight(106)
    w.actions = {}

    def tab(title, groups):
        panel = QWidget()
        row = QHBoxLayout(panel)
        row.setContentsMargins(4, 1, 4, 1)
        row.setSpacing(3)
        for group, items in groups:
            col = QVBoxLayout()
            col.setSpacing(0)
            buttons = QHBoxLayout()
            buttons.setSpacing(1)
            col.addLayout(buttons)
            for name, label, fn in items:
                b = QToolButton()
                b.setIcon(icon(name))
                b.setText(_vi(label))
                b.setToolTip(_vi(label))
                b.setIconSize(QSize(25, 25))
                b.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
                b.setMinimumWidth(55)
                b.setFocusPolicy(Qt.NoFocus)
                b.clicked.connect(lambda checked=False, fun=fn: fun())
                buttons.addWidget(b)
                w.actions.setdefault(name, []).append(b)
            text = QLabel(_vi(group))
            text.setObjectName("group")
            text.setAlignment(Qt.AlignCenter)
            col.addWidget(text)
            row.addLayout(col)
            sep = QFrame()
            sep.setFrameShape(QFrame.VLine)
            row.addWidget(sep)
        row.addStretch()
        bar.addTab(panel, _vi(title))

    def tool(name):
        return lambda: w.activate_tool(name)

    def op(code):
        return lambda: w.boolean_tool(code)

    sketch = (
        "Sketch",
        [
            ("rect", "Rectangle", tool("rect")),
            ("disk", "Circle  C", tool("disk")),
            ("trace", "Line  L", tool("trace")),
            ("poly", "Polygon", tool("poly")),
            ("number", "Nhập số", w.open_size),
        ],
    )
    selection = (
        "Selection",
        [
            ("select", "Đỉnh", tool("vertex")),
            ("box", "Quét chọn", tool("window")),
            ("move", "Move  M", tool("solid")),
            ("rotate", "Rotate  R", tool("rotate")),
        ],
    )
    clipboard = (
        "Clipboard",
        [
            ("copy", "Copy", w.copy_shapes),
            ("paste", "Paste", w.paste_shapes),
            ("delete", "Delete", w.delete_shapes),
        ],
    )
    view = (
        "View",
        [
            ("2D", "Sketch", lambda: w.set_view(0)),
            ("3D", "3D Model", lambda: w.set_view(1)),
            ("fit", "Fit", w.fit_view),
            ("full", "F11", w.fullscreen),
        ],
    )
    tab("Home", [selection, sketch, clipboard, view])
    tab(
        "Modeling",
        [
            sketch,
            (
                "Boolean",
                [
                    ("union", "Union", op("union")),
                    ("subtract", "Subtract", op("subtract")),
                    ("intersect", "Intersect", op("intersect")),
                ],
            ),
            (
                "Modify",
                [
                    ("fillet", "Fillet", lambda: w.corner(True)),
                    ("chamfer", "Chamfer", lambda: w.corner(False)),
                    ("offset", "Offset", w.offset),
                    ("trim", "Trim", tool("trim")),
                    ("extend", "Extend", tool("extend")),
                    ("array", "Array", lambda: w.tabs.setCurrentIndex(1)),
                ],
            ),
        ],
    )
    tab(
        "Edit",
        [
            selection,
            clipboard,
            (
                "History",
                [("undo", "Undo", w.back.click), ("redo", "Redo", w.forward.click)],
            ),
            (
                "Tools",
                [
                    ("measure", "Đo", tool("measure")),
                    ("angle", "Góc", lambda: w.tabs.setCurrentIndex(0)),
                    ("grid", "Lưới", w.grid.toggle),
                ],
            ),
        ],
    )
    tab(
        "View",
        [
            view,
            (
                "Display",
                [("layers", "Layers", w.toggle_side), ("grid", "Grid", w.grid.toggle)],
            ),
        ],
    )
    return bar
