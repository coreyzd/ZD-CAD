# SPDX-License-Identifier: LGPL-2.1-or-later

"""The command tabs: a row of large command buttons with tabs underneath."""

import FreeCAD
import FreeCADGui
from PySide6 import QtCore, QtGui, QtWidgets

from . import layout

ICON_SIZE = 28
SMALL_ICON_SIZE = 16
QUICK_ICON_SIZE = 18


def command_action(name):
    """Return the QAction FreeCAD uses for a command, or None."""
    try:
        command = FreeCADGui.Command.get(name)
        if command is None:
            return None
        actions = command.getAction()
        return actions[0] if actions else None
    except Exception:
        return None


def rename_commands():
    """Give FreeCAD's commands their ZD-CAD names, in menus and tooltips too."""
    for name, label in layout.all_labels().items():
        action = command_action(name)
        if action is None:
            continue
        old = action.text().replace("&", "")
        flat = label.replace("/\n", "/").replace("\n", " ")
        action.setText(flat)
        action.setIconText(label)
        tip = action.toolTip()
        if old and old != flat and f"<b>{old}</b>" in tip:
            action.setToolTip(tip.replace(f"<b>{old}</b>", f"<b>{flat}</b>"))


class ProxyAction(QtGui.QAction):
    """Stands in for a command FreeCAD has not made a QAction for yet.

    FreeCAD creates a command's QAction only when it first puts the command on
    one of its own toolbars or menus. Commands that never get there (ZD-CAD's
    own, and some reference geometry commands) are run through this instead.
    """

    def __init__(self, name, label, parent):
        super().__init__(parent)
        self._name = name
        info = {}
        try:
            info = FreeCADGui.Command.get(name).getInfo()
        except Exception:
            pass
        self.setText(label.replace("/\n", "/").replace("\n", " "))
        self.setIconText(label)
        tip = info.get("toolTip") or ""
        self.setToolTip(f"<b>{self.text()}</b><br>{tip}" if tip else self.text())
        pixmap = info.get("pixmap") or ""
        if pixmap:
            icon = QtGui.QIcon(f":/icons/{pixmap}.svg")
            if icon.isNull() or not icon.availableSizes() and icon.pixmap(16).isNull():
                icon = QtGui.QIcon.fromTheme(pixmap)
            self.setIcon(icon)
        self.triggered.connect(self._run)
        self.refresh()

    def _run(self):
        try:
            FreeCADGui.runCommand(self._name)
        except Exception as error:
            FreeCAD.Console.PrintError(f"ZD-CAD: {self._name} failed: {error}\n")

    def refresh(self):
        """Enable or disable to match whether the command can run right now."""
        try:
            self.setEnabled(bool(FreeCADGui.Command.get(self._name).isActive()))
        except Exception:
            self.setEnabled(False)


def command_exists(name):
    try:
        return FreeCADGui.Command.get(name) is not None
    except Exception:
        return False


class SmallButton(QtWidgets.QToolButton):
    """A small button with its label beside the icon, for stacked columns."""

    def __init__(self, action, parent):
        super().__init__(parent)
        self.setObjectName("ZDSmallButton")
        self.setToolButtonStyle(QtCore.Qt.ToolButtonTextBesideIcon)
        self.setIconSize(QtCore.QSize(SMALL_ICON_SIZE, SMALL_ICON_SIZE))
        self.setAutoRaise(True)
        self.setSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Fixed)
        self.setDefaultAction(action)
        if action.menu() is not None:
            self.setPopupMode(QtWidgets.QToolButton.MenuButtonPopup)
        self._one_line()

    def _one_line(self):
        action = self.defaultAction()
        if action is not None:
            self.setText(action.text().replace("&", ""))

    def actionEvent(self, event):
        # Qt copies the action's two-line label back onto the button whenever
        # the action changes; put the one-line label back.
        super().actionEvent(event)
        self._one_line()


def _action_for(name, label, owner, missing, proxies):
    action = command_action(name)
    if action is None:
        if not command_exists(name):
            missing.append(name)
            return None
        action = ProxyAction(name, label, owner)
        proxies.append(action)
    return action


def _fill(toolbar, items):
    """Add items to a toolbar. Returns (unknown command names, proxy actions)."""
    missing = []
    proxies = []
    for item in items:
        if item == layout.SEP:
            toolbar.addSeparator()
            continue
        if item[0] == "stack":
            column = QtWidgets.QWidget(toolbar)
            column.setObjectName("ZDStack")
            box = QtWidgets.QVBoxLayout(column)
            box.setContentsMargins(2, 0, 2, 0)
            box.setSpacing(0)
            count = 0
            for name, label in item[1]:
                action = _action_for(name, label, toolbar, missing, proxies)
                if action is not None:
                    box.addWidget(SmallButton(action, column))
                    count += 1
            box.addStretch(1)
            if count:
                toolbar.addWidget(column)
            else:
                column.deleteLater()
            continue
        action = _action_for(item[0], item[1], toolbar, missing, proxies)
        if action is not None:
            toolbar.addAction(action)
    return missing, proxies


class CommandTabs(QtWidgets.QToolBar):
    """One toolbar holding a page of buttons per tab, and the tab bar below."""

    def __init__(self, parent):
        super().__init__("Command Tabs", parent)
        self.setObjectName("ZDCommandTabs")
        self.setMovable(False)
        self.setFloatable(False)
        self.toggleViewAction().setVisible(False)
        self._mode = None
        self._proxies = []

        body = QtWidgets.QWidget(self)
        body.setObjectName("ZDCommandTabsBody")
        box = QtWidgets.QVBoxLayout(body)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(0)
        self._pages = QtWidgets.QStackedWidget(body)
        self._tabs = QtWidgets.QTabBar(body)
        self._tabs.setObjectName("ZDCommandTabBar")
        self._tabs.setExpanding(False)
        self._tabs.setDrawBase(False)
        # Always show every tab: without this Qt may squeeze the bar and add
        # scroll arrows when it measures the tabs before the style is applied.
        self._tabs.setUsesScrollButtons(False)
        self._tabs.setElideMode(QtCore.Qt.ElideNone)
        self._tabs.currentChanged.connect(self._pages.setCurrentIndex)
        box.addWidget(self._pages)
        row = QtWidgets.QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)
        row.addWidget(self._tabs)
        row.addStretch(1)
        box.addLayout(row)
        body.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        self.addWidget(body)

    def mode(self):
        return self._mode

    def set_mode(self, mode):
        """Show the tabs for "part", "assembly" or "drawing"."""
        if mode == self._mode:
            return
        self._mode = mode
        self._tabs.blockSignals(True)
        while self._tabs.count():
            self._tabs.removeTab(0)
        self._proxies = []
        while self._pages.count():
            page = self._pages.widget(0)
            self._pages.removeWidget(page)
            page.deleteLater()
        for title, items in layout.TABS.get(mode, []):
            page = QtWidgets.QToolBar(self._pages)
            page.setObjectName("ZDCommandPage")
            page.setMovable(False)
            page.setFloatable(False)
            page.setIconSize(QtCore.QSize(ICON_SIZE, ICON_SIZE))
            page.setToolButtonStyle(QtCore.Qt.ToolButtonTextUnderIcon)
            missing, proxies = _fill(page, items)
            self._proxies.extend(proxies)
            if missing:
                FreeCAD.Console.PrintLog(
                    f"ZD-CAD: {title} tab skipped unknown commands: {', '.join(missing)}\n"
                )
            self._pages.addWidget(page)
            self._tabs.addTab(title)
        self._tabs.blockSignals(False)
        if self._tabs.count():
            self._tabs.setCurrentIndex(0)
            self._pages.setCurrentIndex(0)

    def refresh(self):
        """Update the enabled state of buttons FreeCAD does not manage itself."""
        for proxy in self._proxies:
            proxy.refresh()

    def show_tab(self, title):
        for index in range(self._tabs.count()):
            if self._tabs.tabText(index) == title:
                self._tabs.setCurrentIndex(index)
                return True
        return False

    def current_tab(self):
        return self._tabs.tabText(self._tabs.currentIndex()) if self._tabs.count() else ""


class QuickAccess(QtWidgets.QToolBar):
    """New, open, save, undo, redo and rebuild, always visible."""

    def __init__(self, parent):
        super().__init__("Quick Access", parent)
        self.setObjectName("ZDQuickAccess")
        self.setMovable(False)
        self.setFloatable(False)
        self.toggleViewAction().setVisible(False)
        self.setIconSize(QtCore.QSize(QUICK_ICON_SIZE, QUICK_ICON_SIZE))
        self.setToolButtonStyle(QtCore.Qt.ToolButtonIconOnly)
        _missing, self._proxies = _fill(self, layout.QUICK)

    def refresh(self):
        for proxy in self._proxies:
            proxy.refresh()
