<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# ZDCAD module

Everything ZD-CAD adds on top of FreeCAD belongs in this folder. Keeping ZD-CAD's
code here, and out of FreeCAD's own files, is what keeps merges from upstream small.

The module is switched on by the `BUILD_ZDCAD` CMake option (on by default).

## What it does

When FreeCAD starts with its GUI, `InitGui.py`:

1. applies ZD-CAD's first-run defaults, once (`zdcad/defaults.py`): the ZD-CAD Dark
   theme, SolidWorks mouse navigation, feet-and-inch fractional units;
2. puts the command tabs and quick-access bar on the main window
   (`zdcad/shell.py`, `zdcad/ribbon.py`).

In the Part Design, Sketcher, Part, Surface, Assembly and TechDraw workbenches the
command tabs replace FreeCAD's toolbars. Every other workbench is left as FreeCAD
shows it.

## Where to change things

| To change | Edit |
|---|---|
| Which commands are on which tab, and what they are called | `zdcad/layout.py` |
| Colours of the theme | `Resources/theme/ZD-CAD Dark.yaml` and the constants in `zdcad/theme.py` |
| First-run defaults | `zdcad/defaults.py` (raise `DEFAULTS_VERSION` to re-apply) |
| New Part / New Assembly / New Drawing | `zdcad/commands.py` |

`zdcad/layout.py` is data only. A command that does not exist in the running build
is skipped and reported in the log, so a tab never fails because of one command.

## Trying a change without rebuilding

The module is plain Python. Copy or link this folder into the `Mod` folder of any
FreeCAD 26.3 installation and restart.
