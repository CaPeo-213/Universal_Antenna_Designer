"""Qt display-only localization. Combo box roles and signals retain the source values."""

from PySide6.QtCore import QTranslator
from PySide6.QtWidgets import (
    QComboBox,
    QStyledItemDelegate,
    QStyleOptionComboBox,
    QStylePainter,
    QStyle,
)
from core.vi import vi, GLOSSARY


class DisplayDelegate(QStyledItemDelegate):
    def displayText(self, value, locale):
        return vi(super().displayText(value, locale))


class Choice(QComboBox):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._delegate_vi = DisplayDelegate(self)
        self.setItemDelegate(self._delegate_vi)

    def paintEvent(self, e):
        if self.isEditable():
            return super().paintEvent(e)
        opt = QStyleOptionComboBox()
        self.initStyleOption(opt)
        opt.currentText = vi(opt.currentText)
        p = QStylePainter(self)
        try:
            p.drawComplexControl(QStyle.CC_ComboBox, opt)
            p.drawControl(QStyle.CE_ComboBoxLabel, opt)
        finally:
            p.end()

    def sizeHint(self):
        sz = super().sizeHint()
        if self.count() <= 100:
            w = max(
                (
                    self.fontMetrics().horizontalAdvance(vi(self.itemText(i)))
                    for i in range(self.count())
                ),
                default=0,
            )
            sz.setWidth(max(sz.width(), w + 34))
        return sz

    def showPopup(self):
        if self.count() <= 100:
            self.view().setMinimumWidth(max(self.width(), self.sizeHint().width()))
        super().showPopup()


class StandardButtons(QTranslator):
    def isEmpty(self):
        return False

    def translate(self, context, sourceText, disambiguation=None, n=-1):
        key = sourceText.replace("&", "").casefold()
        if key in GLOSSARY:
            return GLOSSARY[key]
        return None


def install(app):
    app.vi_buttons = StandardButtons(app)
    app.installTranslator(app.vi_buttons)


def toolbar(*args, **kwargs):
    from matplotlib.backends.backend_qtagg import NavigationToolbar2QT

    bar = NavigationToolbar2QT(*args, **kwargs)
    for action in bar.actions():
        tip = action.toolTip()
        action.setText(vi(action.text()))
        action.setToolTip(
            "Khôi phục góc nhìn gốc" if action.text() == "Trang chủ" else vi(tip)
        )
    return bar
