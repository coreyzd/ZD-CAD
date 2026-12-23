<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# ZDCAD module

Everything ZD-CAD adds on top of FreeCAD belongs in this folder. Keeping ZD-CAD's
code here, and out of FreeCAD's own files, is what keeps merges from upstream small.

- `Init.py` runs at start-up, with or without the GUI.
- `InitGui.py` runs at start-up when the GUI is present.

The module is switched on by the `BUILD_ZDCAD` CMake option (on by default).

At this stage the module only writes a line to the log when it loads. Open
View > Panels > Report view and set the log level to show "Log" messages to see it.
