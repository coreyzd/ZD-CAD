# SPDX-License-Identifier: LGPL-2.1-or-later

"""What goes on the command tabs, and what the commands are called.

This file is data only. Each tab is a list of items:

    ("FreeCAD_CommandName", "Label")   a command button
    "|"                                a separator between groups

A "\\n" in a label breaks it over two lines on the command tabs. Menus and
tooltips show the same label on one line.

Commands that do not exist in the running build are skipped, so a tab never
fails because of one missing command.
"""

SEP = "|"


def stack(*items):
    """Up to three small buttons stacked in one column."""
    return ("stack", list(items))


# -- Tabs shown while working on a part --------------------------------------

FEATURES = [
    ("PartDesign_Pad", "Extruded\nBoss/Base"),
    ("PartDesign_Revolution", "Revolved\nBoss/Base"),
    stack(
        ("PartDesign_AdditivePipe", "Swept Boss/Base"),
        ("PartDesign_AdditiveLoft", "Lofted Boss/Base"),
        ("PartDesign_AdditiveHelix", "Helix Boss/Base"),
    ),
    SEP,
    ("PartDesign_Pocket", "Extruded\nCut"),
    ("PartDesign_Hole", "Hole\nWizard"),
    ("PartDesign_Groove", "Revolved\nCut"),
    stack(
        ("PartDesign_SubtractivePipe", "Swept Cut"),
        ("PartDesign_SubtractiveLoft", "Lofted Cut"),
        ("PartDesign_Boolean", "Combine"),
    ),
    SEP,
    ("PartDesign_Fillet", "Fillet"),
    ("PartDesign_LinearPattern", "Linear\nPattern"),
    stack(
        ("PartDesign_Chamfer", "Chamfer"),
        ("PartDesign_Draft", "Draft"),
        ("PartDesign_Thickness", "Shell"),
    ),
    stack(
        ("PartDesign_PolarPattern", "Circular Pattern"),
        ("PartDesign_Mirrored", "Mirror"),
    ),
    SEP,
    ("PartDesign_Plane", "Plane"),
    stack(
        ("PartDesign_Line", "Axis"),
        ("PartDesign_Point", "Point"),
        ("PartDesign_CoordinateSystem", "Coordinate System"),
    ),
]

SKETCH = [
    ("PartDesign_NewSketch", "Sketch"),
    ("Sketcher_LeaveSketch", "Exit\nSketch"),
    ("Sketcher_CompDimensionTools", "Smart\nDimension"),
    SEP,
    stack(
        ("Sketcher_CompLine", "Line"),
        ("Sketcher_CompCreateRectangles", "Rectangle"),
        ("Sketcher_CompSlot", "Slot"),
    ),
    stack(
        ("Sketcher_CompCreateConic", "Circle"),
        ("Sketcher_CompCreateArc", "Arc"),
        ("Sketcher_CompCreateRegularPolygon", "Polygon"),
    ),
    stack(
        ("Sketcher_CompCreateBSpline", "Spline"),
        ("Sketcher_CreatePoint", "Point"),
        ("Sketcher_CreateText", "Text"),
    ),
    SEP,
    ("Sketcher_CompCurveEdition", "Trim\nEntities"),
    ("Sketcher_CompExternal", "Convert\nEntities"),
    ("Sketcher_Offset", "Offset\nEntities"),
    stack(
        ("Sketcher_Symmetry", "Mirror Entities"),
        ("Sketcher_Translate", "Linear Sketch Pattern"),
        ("Sketcher_Rotate", "Circular Sketch Pattern"),
    ),
    stack(
        ("Sketcher_CompCreateFillets", "Sketch Fillet"),
        ("Sketcher_Scale", "Scale Entities"),
        ("Sketcher_ToggleConstruction", "For Construction"),
    ),
    SEP,
    stack(
        ("Sketcher_ConstrainCoincidentUnified", "Coincident"),
        ("Sketcher_CompHorVer", "Horizontal/Vertical"),
        ("Sketcher_ConstrainParallel", "Parallel"),
    ),
    stack(
        ("Sketcher_ConstrainPerpendicular", "Perpendicular"),
        ("Sketcher_ConstrainTangent", "Tangent"),
        ("Sketcher_ConstrainEqual", "Equal"),
    ),
    stack(
        ("Sketcher_ConstrainSymmetric", "Symmetric"),
        ("Sketcher_ConstrainBlock", "Fix"),
    ),
]

SURFACES = [
    ("Part_Extrude", "Extruded\nSurface"),
    ("Part_Revolve", "Revolved\nSurface"),
    ("Part_Sweep", "Swept\nSurface"),
    ("Part_Loft", "Lofted\nSurface"),
    ("Surface_GeomFillSurface", "Boundary\nSurface"),
    ("Surface_Filling", "Filled\nSurface"),
    SEP,
    ("Part_Offset", "Offset\nSurface"),
    ("Part_RuledSurface", "Ruled\nSurface"),
    ("Surface_ExtendFace", "Extend\nSurface"),
    ("MeshPart_CreateFlatFace", "Surface\nFlatten"),
    SEP,
    ("Part_Thickness", "Thicken"),
    ("Part_MakeFace", "Planar\nSurface"),
]

EVALUATE = [
    ("Std_Measure", "Measure"),
    ("Std_MassProperties", "Mass\nProperties"),
    ("Part_SectionCut", "Section\nView"),
    SEP,
    ("Part_CheckGeometry", "Check"),
    ("Sketcher_ValidateSketch", "Check\nSketch"),
    SEP,
    ("Std_VarSet", "Equations"),
    ("Material_Edit", "Materials"),
    ("Std_SetMaterial", "Edit\nMaterial"),
    ("Std_SetAppearance", "Edit\nAppearance"),
]

# -- Tabs shown while working on an assembly ---------------------------------

ASSEMBLY = [
    ("Assembly_Insert", "Insert\nComponents"),
    ("Assembly_InsertNewPart", "New\nPart"),
    ("Assembly_CreateAssembly", "New\nAssembly"),
    SEP,
    ("Assembly_ToggleGrounded", "Fix"),
    ("Assembly_CreateJointFixed", "Lock\nMate"),
    ("Assembly_CreateJointRevolute", "Hinge\nMate"),
    ("Assembly_CreateJointCylindrical", "Concentric\nMate"),
    ("Assembly_CreateJointSlider", "Slider\nMate"),
    ("Assembly_CreateJointDistance", "Coincident/\nDistance"),
    ("Assembly_CreateJointParallel", "Parallel\nMate"),
    ("Assembly_CreateJointPerpendicular", "Perpendicular\nMate"),
    ("Assembly_CreateJointAngle", "Angle\nMate"),
    SEP,
    ("Part_LinkArrays", "Component\nPattern"),
    ("Assembly_SolveAssembly", "Rebuild\nMates"),
    SEP,
    ("Assembly_CreateBom", "Bill of\nMaterials"),
    ("Assembly_CreateView", "Exploded\nView"),
    ("Assembly_CreateSimulation", "Motion\nStudy"),
]

# -- Tabs shown while working on a drawing -----------------------------------

DRAWING = [
    ("TechDraw_PageTemplate", "New\nSheet"),
    ("TechDraw_View", "Model\nView"),
    ("TechDraw_SectionGroup", "Section\nView"),
    ("TechDraw_DetailView", "Detail\nView"),
    ("TechDraw_BrokenView", "Break\nView"),
    ("TechDraw_ClipGroup", "Crop\nView"),
    SEP,
    ("TechDraw_SpreadsheetView", "Table"),
    ("TechDraw_FillTemplateFields", "Title Block\nFields"),
    SEP,
    ("TechDraw_RedrawPage", "Rebuild"),
    ("TechDraw_PrintAll", "Print\nAll Sheets"),
    ("TechDraw_ExportPageDXF", "Export\nDXF"),
]

ANNOTATION = [
    ("TechDraw_CompDimensionTools", "Smart\nDimension"),
    ("TechDraw_Balloon", "Balloon"),
    ("TechDraw_RichTextAnnotation", "Note"),
    ("TechDraw_LeaderLine", "Leader"),
    SEP,
    ("TechDraw_WeldSymbol", "Weld\nSymbol"),
    ("TechDraw_SurfaceFinishSymbols", "Surface\nFinish"),
    ("TechDraw_HoleShaftFit", "Hole/Shaft\nFit"),
    SEP,
    ("TechDraw_ExtensionCircleCenterLinesGroup", "Center\nMark"),
    ("TechDraw_CenterLineGroup", "Centerline"),
    ("TechDraw_GeometricHatch", "Area\nHatch/Fill"),
    ("TechDraw_ExtensionThreadsGroup", "Cosmetic\nThread"),
]

# mode -> ordered list of (tab title, items)
TABS = {
    "part": [
        ("Features", FEATURES),
        ("Sketch", SKETCH),
        ("Surfaces", SURFACES),
        ("Evaluate", EVALUATE),
    ],
    "assembly": [
        ("Assembly", ASSEMBLY),
        ("Sketch", SKETCH),
        ("Evaluate", EVALUATE),
    ],
    "drawing": [
        ("Drawing", DRAWING),
        ("Annotation", ANNOTATION),
        ("Sketch", SKETCH),
    ],
}

# FreeCAD workbench -> ZD-CAD mode. Any other workbench is left exactly as
# FreeCAD shows it, with its own toolbars.
WORKBENCH_MODE = {
    "PartDesignWorkbench": "part",
    "SketcherWorkbench": "part",
    "PartWorkbench": "part",
    "SurfaceWorkbench": "part",
    "AssemblyWorkbench": "assembly",
    "TechDrawWorkbench": "drawing",
}

# Buttons on the quick-access bar, left to right.
QUICK = [
    ("ZD_NewPart", "New Part"),
    ("ZD_NewAssembly", "New Assembly"),
    ("ZD_NewDrawing", "New Drawing"),
    SEP,
    ("Std_Open", "Open"),
    ("Std_Save", "Save"),
    ("Std_Print", "Print"),
    SEP,
    ("Std_Undo", "Undo"),
    ("Std_Redo", "Redo"),
    ("Std_Refresh", "Rebuild"),
]


# Command name prefix -> Python module that registers those commands. FreeCAD
# imports the module if a command is not known yet.
COMMAND_MODULES = {
    "PartDesign_": "PartDesignGui",
    "Sketcher_": "SketcherGui",
    "Part_": "PartGui",
    "Surface_": "SurfaceGui",
    "MeshPart_": "MeshFlatteningCommand",
    "TechDraw_": "TechDrawGui",
    "Material_": "MatGui",
    "ZD_": "zdcad.commands",
}


def module_for(command):
    for prefix, module in COMMAND_MODULES.items():
        if command.startswith(prefix):
            return module
    return "FreeCAD"


def flatten(items):
    """Yield every (command, label) in a tab, looking inside stacks."""
    for item in items:
        if item == SEP:
            continue
        if item[0] == "stack":
            yield from item[1]
        else:
            yield item


def all_labels():
    """Return {command name: label} for every command named in this file."""
    labels = {}
    for tabs in TABS.values():
        for _title, items in tabs:
            for command, label in flatten(items):
                labels.setdefault(command, label)
    for command, label in flatten(QUICK):
        labels.setdefault(command, label)
    return labels
