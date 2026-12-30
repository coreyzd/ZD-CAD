# SPDX-License-Identifier: LGPL-2.1-or-later

"""Puts the ZD-CAD interface on FreeCAD's main window.

In part, assembly and drawing work the command tabs replace FreeCAD's own
toolbars. In any other workbench FreeCAD's toolbars are left as they are.
"""

import FreeCAD
import FreeCADGui
from PySide6 import QtCore, QtWidgets

from . import commands, inputs, layout, ribbon, theme

# FreeCAD toolbars that stay visible next to the command tabs.
KEEP_VISIBLE = {"View"}
# FreeCAD builds this toolbar itself from settings ZD-CAD writes at start-up
# (see actions.py). It is never shown: it exists so that FreeCAD creates a
# real action, with its drop-down menu and enabled state, for every command
# on the command tabs.
HOLDER_TOOLBAR = "ZD-CAD commands"


class Shell(QtCore.QObject):
    def __init__(self, main_window):
        super().__init__(main_window)
        self._window = main_window
        self._in_sketch = False
        self._tab_before_sketch = None

        commands.register()
        self._inputs = inputs.install(main_window)

        self._quick = ribbon.QuickAccess(main_window)
        self._tabs = ribbon.CommandTabs(main_window)
        style = theme.shell_stylesheet()
        self._quick.setStyleSheet(style)
        self._tabs.setStyleSheet(style)
        self._own = {self._quick, self._tabs}

        first = self._first_toolbar()
        if first is not None:
            main_window.insertToolBar(first, self._quick)
        else:
            main_window.addToolBar(QtCore.Qt.TopToolBarArea, self._quick)
        main_window.insertToolBarBreak(self._quick)
        main_window.addToolBarBreak(QtCore.Qt.TopToolBarArea)
        main_window.addToolBar(QtCore.Qt.TopToolBarArea, self._tabs)
        self._tabs.hide()

        main_window.workbenchActivated.connect(self._on_workbench)
        self._watch = QtCore.QTimer(self)
        self._watch.setInterval(300)
        self._watch.timeout.connect(self._tick)
        self._watch.start()

        active = FreeCADGui.activeWorkbench()
        self._on_workbench(type(active).__name__ if active else "")

    # -- which toolbars show -------------------------------------------------

    def _first_toolbar(self):
        for toolbar in self._native_toolbars():
            if self._window.toolBarArea(toolbar) == QtCore.Qt.TopToolBarArea:
                return toolbar
        return None

    def _native_toolbars(self):
        """FreeCAD's own toolbars: direct children of the main window."""
        found = []
        for toolbar in self._window.findChildren(
            QtWidgets.QToolBar, options=QtCore.Qt.FindDirectChildrenOnly
        ):
            if toolbar not in self._own:
                found.append(toolbar)
        return found

    def _mode(self):
        return self._tabs.mode() if self._tabs.isVisible() else None

    def _on_workbench(self, name):
        mode = layout.WORKBENCH_MODE.get(str(name))
        if mode is None:
            # Not a ZD-CAD mode: step aside and let FreeCAD show its toolbars.
            self._tabs.hide()
            self._tabs.set_mode(None)
            QtCore.QTimer.singleShot(0, self._hide_holder)
            QtCore.QTimer.singleShot(400, self._hide_holder)
            return
        ribbon.rename_commands()
        self._tabs.set_mode(mode)
        self._tabs.show()
        self._hide_native()
        # FreeCAD restores toolbar visibility shortly after a workbench
        # change, so hide again once it has finished.
        QtCore.QTimer.singleShot(0, self._hide_native)
        QtCore.QTimer.singleShot(400, self._hide_native)

    def _hide_holder(self):
        for toolbar in self._native_toolbars():
            if toolbar.windowTitle() == HOLDER_TOOLBAR or toolbar.objectName() == HOLDER_TOOLBAR:
                toolbar.hide()

    def _hide_native(self):
        if not self._tabs.isVisible():
            return
        for toolbar in self._native_toolbars():
            if toolbar.objectName() not in KEEP_VISIBLE and toolbar.isVisible():
                toolbar.hide()

    # -- follow what the user is doing ---------------------------------------

    def _tick(self):
        if not self._tabs.isVisible():
            return
        self._hide_native()
        self._tabs.refresh()
        self._quick.refresh()
        in_sketch = self._editing_sketch()
        if in_sketch and not self._in_sketch:
            self._tab_before_sketch = self._tabs.current_tab()
            self._tabs.show_tab("Sketch")
        elif self._in_sketch and not in_sketch:
            if self._tabs.current_tab() == "Sketch" and self._tab_before_sketch:
                self._tabs.show_tab(self._tab_before_sketch)
        self._in_sketch = in_sketch

    @staticmethod
    def _editing_sketch():
        try:
            document = FreeCADGui.ActiveDocument
            editing = document.getInEdit() if document else None
            return bool(editing) and editing.Object.isDerivedFrom("Sketcher::SketchObject")
        except Exception:
            return False


_shell = None


def install():
    """Create the shell once the main window exists. Safe to call twice."""
    global _shell
    if _shell is not None:
        return _shell
    window = FreeCADGui.getMainWindow()
    if window is None:
        return None
    _shell = Shell(window)
    return _shell
