# SPDX-License-Identifier: LGPL-2.1-or-later

"""Makes value boxes ready to be typed over.

FreeCAD selects only the leading number when a value box opens. With
feet-and-inch fractions a value reads like 8" + 5/8", so only the "8" is
selected and typing a new value leaves the rest behind. ZD-CAD selects the
whole value instead: when a dialog opens, and when a value box is reached
with the Tab key.
"""

from PySide6 import QtCore, QtWidgets

VALUE_BOX_CLASSES = ("QuantitySpinBox", "InputField")
KEYBOARD_REASONS = (
    QtCore.Qt.TabFocusReason,
    QtCore.Qt.BacktabFocusReason,
    QtCore.Qt.ShortcutFocusReason,
)


def _is_value_box(widget):
    name = widget.metaObject().className() if widget is not None else ""
    return any(part in name for part in VALUE_BOX_CLASSES)


def _line_edit_of(widget):
    if isinstance(widget, QtWidgets.QLineEdit):
        return widget
    return widget.findChild(QtWidgets.QLineEdit) if widget is not None else None


class SelectWholeValue(QtCore.QObject):
    """Application event filter that selects the whole value in value boxes."""

    def eventFilter(self, watched, event):
        kind = event.type()
        if kind == QtCore.QEvent.Show and isinstance(watched, QtWidgets.QDialog):
            # After the dialog has finished its own set-up.
            QtCore.QTimer.singleShot(0, lambda dialog=watched: self._select_in(dialog))
        elif kind == QtCore.QEvent.FocusIn and event.reason() in KEYBOARD_REASONS:
            box = watched if _is_value_box(watched) else watched.parent()
            if _is_value_box(box):
                edit = _line_edit_of(box)
                if edit is not None and not edit.isReadOnly():
                    QtCore.QTimer.singleShot(0, edit.selectAll)
        return False

    @staticmethod
    def _select_in(dialog):
        # The dialog has no focused widget yet at this point (focus arrives
        # when the window is activated), so select in every value box it holds.
        try:
            boxes = [w for w in dialog.findChildren(QtWidgets.QWidget) if _is_value_box(w)]
        except RuntimeError:  # the dialog has already been closed
            return
        for box in boxes:
            edit = _line_edit_of(box)
            if edit is not None and not edit.isReadOnly() and box.isEnabled():
                edit.selectAll()


def install(parent):
    """Install the filter on the application. Returns it so it stays alive."""
    watcher = SelectWholeValue(parent)
    QtWidgets.QApplication.instance().installEventFilter(watcher)
    return watcher
