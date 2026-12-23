# SPDX-License-Identifier: LGPL-2.1-or-later

# ZD-CAD module: everything ZD-CAD adds on top of FreeCAD lives in this folder,
# so merges from upstream FreeCAD rarely touch the same files.

SET(ZDCAD_SRCS
    Init.py
    InitGui.py
    README.md
)
SOURCE_GROUP("" FILES ${ZDCAD_SRCS})

ADD_CUSTOM_TARGET(ZDCAD ALL
    SOURCES ${ZDCAD_SRCS}
)

fc_copy_sources(ZDCAD "${CMAKE_BINARY_DIR}/Mod/ZDCAD" ${ZDCAD_SRCS})

INSTALL(
    FILES
        ${ZDCAD_SRCS}
    DESTINATION
        Mod/ZDCAD
)
