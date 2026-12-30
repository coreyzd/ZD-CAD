# SPDX-License-Identifier: LGPL-2.1-or-later

# ZD-CAD module: everything ZD-CAD adds on top of FreeCAD lives in this folder,
# so merges from upstream FreeCAD rarely touch the same files.

SET(ZDCAD_SRCS
    Init.py
    InitGui.py
    README.md
)

SET(ZDCAD_Package_SRCS
    zdcad/__init__.py
    zdcad/actions.py
    zdcad/commands.py
    zdcad/defaults.py
    zdcad/inputs.py
    zdcad/layout.py
    zdcad/ribbon.py
    zdcad/shell.py
    zdcad/theme.py
)

SET(ZDCAD_Theme_SRCS
    "Resources/theme/ZD-CAD Dark.yaml"
)

SET(ZDCAD_All_SRCS
    ${ZDCAD_SRCS}
    ${ZDCAD_Package_SRCS}
    ${ZDCAD_Theme_SRCS}
)

SOURCE_GROUP("" FILES ${ZDCAD_SRCS})

ADD_CUSTOM_TARGET(ZDCAD ALL
    SOURCES ${ZDCAD_All_SRCS}
)

fc_copy_sources(ZDCAD "${CMAKE_BINARY_DIR}/Mod/ZDCAD" ${ZDCAD_All_SRCS})

INSTALL(
    FILES
        ${ZDCAD_SRCS}
    DESTINATION
        Mod/ZDCAD
)
INSTALL(
    FILES
        ${ZDCAD_Package_SRCS}
    DESTINATION
        Mod/ZDCAD/zdcad
)
INSTALL(
    FILES
        ${ZDCAD_Theme_SRCS}
    DESTINATION
        Mod/ZDCAD/Resources/theme
)
