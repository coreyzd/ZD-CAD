<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# ZD-CAD

ZD-CAD is an open source CAD program for mechanical design and drafting that
follows the workflow and screen layout SolidWorks users already know. It is a
fork of [FreeCAD](https://github.com/FreeCAD/FreeCAD) and keeps tracking
FreeCAD's releases.

**Status: just started.** At the moment this is FreeCAD 26.3 plus an empty
ZD-CAD module. Nothing in it is ready for real work yet.

## Aims

- A SolidWorks-style interface: command tabs, feature tree, property panel,
  familiar mouse navigation and shortcuts, with built-in light and dark themes
- Configurations and design tables for parts and assemblies
- Shop drawings with bills of materials, and 1:1 printing of flattened patterns
- Materials with weight calculation
- Piping built from a company's own standard parts
- Later: point cloud tools for working from laser scans
- Windows and Linux (Wayland)

## How the repository is organised

| Branch | What it is |
|---|---|
| `zd-main` | ZD-CAD. Based on a FreeCAD release, plus ZD-CAD's changes. Work goes here. |
| `main` | An untouched copy of FreeCAD's `main`, used only for bringing in upstream changes. Do not commit to it. |

ZD-CAD's own code lives in [`src/Mod/ZDCAD`](../src/Mod/ZDCAD). Changes to
FreeCAD's own files are kept as small as possible so that merging new FreeCAD
releases stays easy. See [`zd/SYNCING.md`](../zd/SYNCING.md).

## Building

ZD-CAD builds exactly as FreeCAD does. Follow FreeCAD's instructions in the
[upstream README](../README.md) and
[developer handbook](https://freecad.github.io/DevelopersHandbook/), using the
`zd-main` branch and cloning with submodules:

```
git clone --recurse-submodules -b zd-main https://github.com/coreyzd/ZD-CAD.git
```

## Getting a ready-made build

The "ZD-CAD package" workflow builds ZD-CAD for Windows and Linux. Open the
Actions tab, choose "ZD-CAD package", click "Run workflow" and pick `zd-main`.
A run takes a few hours. When it finishes, its page lists three downloads: a
Windows portable build (.7z), a Windows installer and a Linux AppImage.

Use the portable build or the AppImage for now. ZD-CAD has not been renamed
yet, so the installer installs it as "FreeCAD" and would replace an existing
FreeCAD 26.3 installation. For the same reason ZD-CAD currently shares its
settings folder with FreeCAD 26.3 on the same computer.

## Licence and credit

ZD-CAD is licensed under LGPL-2.1-or-later, the same licence as FreeCAD (see
[LICENSE](../LICENSE)). Almost all of the code here is the work of the FreeCAD
project and its contributors. ZD-CAD is not affiliated with or endorsed by the
FreeCAD project, and has no connection with Dassault Systèmes or SOLIDWORKS.

Problems with ZD-CAD should be reported here, not to FreeCAD.
