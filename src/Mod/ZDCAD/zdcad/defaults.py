# SPDX-License-Identifier: LGPL-2.1-or-later

"""Settings ZD-CAD changes once, the first time it starts.

Everything here is an ordinary preference the user can change afterwards.
ZD-CAD records that it has run so it never overrides a later choice.
"""

import FreeCAD

from . import theme

OWN = "User parameter:BaseApp/Preferences/Mod/ZDCAD"
# Raise this when a new first-run default should reach existing users too.
DEFAULTS_VERSION = 1

UNIT_SCHEMA_FEET_INCHES = 5  # FreeCAD's "Building US (ft-in, sqft, cft)"


def apply_first_run():
    """Apply ZD-CAD's defaults if this version of them has not been applied."""
    own = FreeCAD.ParamGet(OWN)
    if own.GetInt("DefaultsVersion", 0) >= DEFAULTS_VERSION:
        return False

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

    own.SetInt("DefaultsVersion", DEFAULTS_VERSION)
    return True
