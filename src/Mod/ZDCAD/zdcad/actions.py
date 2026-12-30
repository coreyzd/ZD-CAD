# SPDX-License-Identifier: LGPL-2.1-or-later

"""Makes FreeCAD create a real action for every command ZD-CAD shows.

FreeCAD only creates a command's QAction when the command sits on one of its
own toolbars. ZD-CAD therefore describes one extra toolbar to FreeCAD, using
the same settings FreeCAD's "Customize > Toolbars" dialog writes, listing
every command on the command tabs. FreeCAD builds it for each workbench; the
shell keeps it hidden and borrows its actions.
"""

import FreeCAD

from . import layout

GROUP = "User parameter:BaseApp/Workbench/Global/Toolbar/ZDCAD"
TITLE = "ZD-CAD commands"


def write_holder_toolbar():
    """(Re)write the settings describing the holder toolbar."""
    group = FreeCAD.ParamGet(GROUP)
    group.Clear()
    group.SetString("Name", TITLE)
    group.SetBool("Active", True)
    for command in layout.all_labels():
        group.SetString(command, layout.module_for(command))
