# SPDX-License-Identifier: LGPL-2.1-or-later

"""ZD-CAD module for FreeCAD: start-up code that runs only with the GUI.

Applies ZD-CAD's first-run defaults, then puts the SolidWorks-style command
tabs on the main window once it is ready.
"""

import FreeCAD


def _zdcad_start():
    try:
        from PySide6 import QtCore
        from zdcad import actions, commands, defaults, shell

        commands.register()
        actions.write_holder_toolbar()
        defaults.apply_first_run()
        # Wait for FreeCAD to finish building its window and first workbench.
        QtCore.QTimer.singleShot(0, shell.install)
    except Exception as error:  # never stop FreeCAD from starting
        import traceback

        FreeCAD.Console.PrintError(f"ZD-CAD shell failed to start: {error}\n")
        FreeCAD.Console.PrintLog(traceback.format_exc())


_zdcad_start()
