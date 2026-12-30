# SPDX-License-Identifier: LGPL-2.1-or-later

"""Settings ZD-CAD changes once, the first time it starts.

Everything here is an ordinary preference the user can change afterwards.
ZD-CAD records that it has run so it never overrides a later choice.
"""

import FreeCAD

from . import theme

OWN = "User parameter:BaseApp/Preferences/Mod/ZDCAD"

UNIT_SCHEMA_FEET_INCHES = 5  # FreeCAD's "Building US (ft-in, sqft, cft)"


def _version_1():
    prefs = "User parameter:BaseApp/Preferences"
    theme.apply()

    # Mouse: SolidWorks-style orbit, pan and zoom.
    view = FreeCAD.ParamGet(f"{prefs}/View")
    view.SetString("NavigationStyle", "Gui::SolidWorksNavigationStyle")

    # Units: feet and inches with fractions down to 1/16", as on shop drawings.
    units = FreeCAD.ParamGet(f"{prefs}/Units")
    units.SetInt("UserSchema", UNIT_SCHEMA_FEET_INCHES)
    units.SetInt("FracInch", 16)

    # Start in part modelling, and skip FreeCAD's own first-start chooser:
    # the choices it offers are the ones made here.
    FreeCAD.ParamGet(f"{prefs}/General").SetString("AutoloadModule", "PartDesignWorkbench")
    FreeCAD.ParamGet(f"{prefs}/Mod/Start").SetBool("FirstStart2024", False)


def _version_2():
    # Flat 3D view background and a solid, readable sketch grid.
    theme.apply_view_background()


# Each step runs once per user, in order. To change a default for people who
# already use ZD-CAD, add a step; never edit one that has shipped.
STEPS = [_version_1, _version_2]


def apply_first_run():
    """Run the default-setting steps this user has not had yet."""
    own = FreeCAD.ParamGet(OWN)
    done = own.GetInt("DefaultsVersion", 0)
    if done >= len(STEPS):
        return False
    for step in STEPS[done:]:
        step()
    own.SetInt("DefaultsVersion", len(STEPS))
    return True
