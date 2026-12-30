<!-- SPDX-License-Identifier: LGPL-2.1-or-later -->

# Keeping ZD-CAD in step with FreeCAD

ZD-CAD is a soft fork: it follows FreeCAD's releases instead of drifting away
from them. FreeCAD publishes three releases a year (26.3, then 27.1, and so on).

## Rules that keep merges easy

1. ZD-CAD's own code goes in `src/Mod/ZDCAD/`, `zd/` and files prefixed `zd_`
   under `.github/workflows/`. FreeCAD never touches these.
2. Change one of FreeCAD's own files only when there is no other way, and keep
   the change small. Every such change is a possible conflict at the next merge.
3. A fix that would help every FreeCAD user belongs upstream. Contributions to
   FreeCAD must follow its `CONTRIBUTING.md` and `AI_POLICY.md`.
4. Never commit to `main`. It mirrors FreeCAD's `main`.

## Files of FreeCAD's that ZD-CAD has changed

Keep this list up to date. It is the checklist for every merge.

| File | Change |
|---|---|
| `src/Mod/CMakeLists.txt` | Adds the `ZDCAD` module |
| `cMake/FreeCAD_Helpers/InitializeFreeCADBuildOptions.cmake` | Adds the `BUILD_ZDCAD` option |
| `cMake/FreeCAD_Helpers/PrintFinalReport.cmake` | Reports `BUILD_ZDCAD` |
| `src/Gui/GLPainter.cpp` | Selection rectangle: fill tinted with the outline colour at 22% opacity (was white at 50%), outline 1.5 px (was 4 px) |

## Bringing in a new FreeCAD release

One-time setup in a clone:

```
git remote add upstream https://github.com/FreeCAD/FreeCAD.git
```

For each release (the example uses 27.1):

```
git fetch upstream --tags
git checkout zd-main
git checkout -b zd/merge-27.1
git merge 27.1
git submodule update --init --recursive
```

Resolve any conflicts using the table above, build and test on Windows and
Linux, then open a pull request from `zd/merge-27.1` into `zd-main`.

Point releases on a release branch (for example `upstream/releases/FreeCAD-26-3`)
are merged the same way.

To refresh the `main` mirror, use "Sync fork" on the GitHub page for the `main`
branch.
