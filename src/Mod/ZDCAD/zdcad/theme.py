# SPDX-License-Identifier: LGPL-2.1-or-later

"""The ZD-CAD Dark theme: applied once on first start, changeable afterwards."""

import os
import xml.etree.ElementTree as ET

import FreeCAD

THEME_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "Resources", "theme")
TOKENS = os.path.join(THEME_DIR, "ZD-CAD Dark.yaml")

ACCENT = "#3b82f6"
SURFACE = "#222835"
SURFACE_LOW = "#1c212b"
SURFACE_HIGH = "#2a3140"
HOVER = "#323b4d"
BORDER = "#2f3747"
TEXT = "#d5dbe6"
TEXT_MUTED = "#8b95a7"
TEXT_DISABLED = "#5f6a7d"


def _rgba(hex_colour, alpha=255):
    """'#rrggbb' -> FreeCAD's packed 0xRRGGBBAA colour value."""
    return (int(hex_colour.lstrip("#"), 16) << 8) | alpha


def _apply_pack(path):
    """Apply a FreeCAD preference pack (.cfg) file to the user's settings."""
    setters = {
        "FCBool": lambda g, n, v: g.SetBool(n, v == "1"),
        "FCInt": lambda g, n, v: g.SetInt(n, int(v)),
        "FCUInt": lambda g, n, v: g.SetUnsigned(n, int(v)),
        "FCFloat": lambda g, n, v: g.SetFloat(n, float(v)),
    }

    def walk(node, group_path):
        group = FreeCAD.ParamGet(group_path)
        for child in node:
            name = child.get("Name")
            if child.tag == "FCParamGroup":
                walk(child, f"{group_path}/{name}")
            elif child.tag == "FCText":
                group.SetString(name, child.text or "")
            elif child.tag in setters:
                setters[child.tag](group, name, child.get("Value"))

    root = ET.parse(path).getroot().find("FCParamGroup")  # the "Root" group
    for top in root:
        if top.tag == "FCParamGroup":
            walk(top, f"User parameter:{top.get('Name')}")


def apply():
    """Switch the user's settings to the ZD-CAD Dark theme."""
    base_pack = os.path.join(
        FreeCAD.getResourceDir(), "Gui", "PreferencePacks", "FreeCAD Dark", "FreeCAD Dark.cfg"
    )
    if os.path.exists(base_pack):
        try:
            _apply_pack(base_pack)
        except Exception as error:
            FreeCAD.Console.PrintWarning(f"ZD-CAD: could not apply the base dark theme: {error}\n")

    prefs = "User parameter:BaseApp/Preferences"
    themes = FreeCAD.ParamGet(f"{prefs}/Themes")
    for index in (1, 2, 3):
        themes.SetUnsigned(f"ThemeAccentColor{index}", _rgba(ACCENT))

    view = FreeCAD.ParamGet(f"{prefs}/View")
    view.SetBool("Simple", False)
    view.SetBool("Gradient", True)
    view.SetBool("RadialGradient", False)
    view.SetBool("UseBackgroundColorMid", False)
    view.SetUnsigned("BackgroundColor2", _rgba("#262d3b"))  # top of the 3D view
    view.SetUnsigned("BackgroundColor3", _rgba("#171b23"))  # bottom of the 3D view
    view.SetUnsigned("BackgroundColor", _rgba(SURFACE_LOW))
    view.SetUnsigned("DefaultShapeColor", _rgba("#9aa7b8"))

    tree = FreeCAD.ParamGet(f"{prefs}/TreeView")
    tree.SetUnsigned("TreeEditColor", _rgba(ACCENT))
    tree.SetUnsigned("TreeActiveColor", _rgba("#243a5e"))

    main_window = FreeCAD.ParamGet(f"{prefs}/MainWindow")
    main_window.SetString("StyleSheet", "FreeCAD.qss")
    main_window.SetString("ThemeStyleParametersFile", TOKENS)
    # Changing "Theme" last makes FreeCAD reload the style with the new tokens.
    main_window.SetString("Theme", "FreeCAD Dark")


def shell_stylesheet():
    """Style for ZD-CAD's own widgets: the command tabs and quick-access bar."""
    return f"""
    QToolBar#ZDCommandTabs, QToolBar#ZDQuickAccess {{
        background: {SURFACE_LOW}; border: none; padding: 0px; spacing: 0px;
    }}
    QToolBar#ZDQuickAccess {{ padding: 2px 6px; spacing: 2px; }}
    QWidget#ZDCommandTabsBody {{ background: {SURFACE_LOW}; }}
    QToolBar#ZDCommandPage {{
        background: {SURFACE}; border: none; border-bottom: 1px solid {BORDER};
        padding: 4px 6px; spacing: 1px;
    }}
    QToolBar#ZDCommandPage::separator {{
        background: {BORDER}; width: 1px; margin: 6px 5px;
    }}
    QToolBar#ZDCommandPage QToolButton {{
        color: {TEXT}; background: transparent; border: 1px solid transparent;
        border-radius: 5px; padding: 4px 5px 3px 5px; margin: 0px; font-size: 11px;
        min-width: 46px;
    }}
    QToolBar#ZDCommandPage QToolButton#ZDSmallButton {{
        min-width: 0px; padding: 1px 6px 1px 3px; text-align: left; border-radius: 4px;
    }}
    QWidget#ZDStack {{ background: transparent; }}
    QToolBar#ZDCommandPage QToolButton::menu-button {{ border: none; width: 12px; }}
    QToolBar#ZDCommandPage QToolButton:hover, QToolBar#ZDQuickAccess QToolButton:hover {{
        background: {HOVER}; border-color: {BORDER};
    }}
    QToolBar#ZDCommandPage QToolButton:pressed, QToolBar#ZDCommandPage QToolButton:checked {{
        background: #243a5e; border-color: {ACCENT};
    }}
    QToolBar#ZDCommandPage QToolButton:disabled {{ color: {TEXT_DISABLED}; }}
    QToolBar#ZDQuickAccess QToolButton {{
        background: transparent; border: 1px solid transparent; border-radius: 4px; padding: 3px;
    }}
    QTabBar#ZDCommandTabBar {{ background: {SURFACE_LOW}; border: none; }}
    QTabBar#ZDCommandTabBar::tab {{
        color: {TEXT_MUTED}; background: transparent; border: none;
        border-top: 2px solid transparent; padding: 5px 14px 6px 14px; margin: 0px;
        font-size: 12px; min-width: 0px;
    }}
    QTabBar#ZDCommandTabBar::tab:hover {{ color: {TEXT}; background: {SURFACE}; }}
    QTabBar#ZDCommandTabBar::tab:selected {{
        color: {TEXT}; background: {SURFACE}; border-top: 2px solid {ACCENT}; font-weight: 600;
    }}
    """
