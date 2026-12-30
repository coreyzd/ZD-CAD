# SPDX-License-Identifier: LGPL-2.1-or-later

"""ZD-CAD's own commands: new part, new assembly, new drawing."""

import FreeCAD
import FreeCADGui


def _new_document(workbench):
    doc = FreeCAD.newDocument()
    FreeCADGui.activateWorkbench(workbench)
    return doc


class NewPart:
    """Start a part: a new document holding one empty body."""

    def GetResources(self):
        return {
            "Pixmap": "PartDesign_Body",
            "MenuText": "New Part",
            "ToolTip": "Creates a new part",
        }

    def Activated(self):
        doc = _new_document("PartDesignWorkbench")
        doc.openTransaction("New Part")
        body = doc.addObject("PartDesign::Body", "Body")
        doc.commitTransaction()
        doc.recompute()
        try:
            FreeCADGui.ActiveDocument.ActiveView.setActiveObject("pdbody", body)
            FreeCADGui.SendMsgToActiveView("ViewFit")
        except Exception:  # the view may not be ready yet; the body still exists
            pass

    def IsActive(self):
        return True


class NewAssembly:
    """Start an assembly: a new document holding one empty assembly."""

    def GetResources(self):
        return {
            "Pixmap": "Geoassembly",
            "MenuText": "New Assembly",
            "ToolTip": "Creates a new assembly",
        }

    def Activated(self):
        _new_document("AssemblyWorkbench")
        FreeCADGui.runCommand("Assembly_CreateAssembly")

    def IsActive(self):
        return True


class NewDrawing:
    """Start a drawing: a new sheet in the current document, or in a new one."""

    def GetResources(self):
        return {
            "Pixmap": "actions/TechDraw_PageDefault",
            "MenuText": "New Drawing",
            "ToolTip": "Creates a drawing sheet for the current document",
        }

    def Activated(self):
        if FreeCAD.ActiveDocument is None:
            FreeCAD.newDocument()
        FreeCADGui.activateWorkbench("TechDrawWorkbench")
        FreeCADGui.runCommand("TechDraw_PageDefault")

    def IsActive(self):
        return True


_registered = False


def register():
    """Register ZD-CAD's commands with FreeCAD. Safe to call more than once."""
    global _registered
    if _registered:
        return
    _registered = True
    FreeCADGui.addCommand("ZD_NewPart", NewPart())
    FreeCADGui.addCommand("ZD_NewAssembly", NewAssembly())
    FreeCADGui.addCommand("ZD_NewDrawing", NewDrawing())


register()
