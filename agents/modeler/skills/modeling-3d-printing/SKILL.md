---
name: modeling-3d-printing
title: "Design for 3D Printing: FDM and Resin Print-Ready Files"
description: "Designs a 3D model for 3D printing on FDM and resin printers: wall, clearance, hole and overhang rules, inserts, drain holes, 3MF or STL, print checks."
license: Apache-2.0
compatibility: "Requires: uv (runs the printability check and the clearance coupon scripts). Needs no slicer and no printer. macOS/Linux."
rules:
  - match((?i)\b(design\w*|model\w*|dimension\w*|size|optimi[sz]\w*|prepar\w*|adapt\w*|make|check|fix)\b.{0,60}\b(for|to)\s+(fdm|fff|msla|sla|resin\s+print\w*|3d[- ]?print(ing|er|ers|ed)?)\b)
  - match((?i)\b(printab(le|ility)|print[- ]ready|print[- ]in[- ]place)\b.{0,40}\b(part|parts|model|stl|3mf|geometry|design|enclosure|bracket|hinge|fdm|resin)\b|\b(part|model|stl|3mf|design|enclosure|bracket|hinge)\b.{0,40}\b(printab(le|ility)|print[- ]ready|print[- ]in[- ]place)\b)
  - match((?i)\b(wall thickness|overhangs?|bridg(e|es|ing)|clearances?|toleranc\w+|layer lines?|layer adhesion|warping|shrinkage|elephant'?s foot|snap[- ]fits?|press[- ]fits?|living hinges?|support (material|structures?))\b.{0,80}\b(3d[- ]?print\w*|fdm|slicer|filament|pla|petg|tpu|nozzle|printed (part|parts|case|enclosure|lid|model))\b)
  - match((?i)\b(3d[- ]?print\w*|fdm|slicer|filament|pla|petg|tpu|nozzle|printed (part|parts|case|enclosure|lid|model))\b.{0,80}\b(wall thickness|overhangs?|bridg(e|es|ing)|clearances?|toleranc\w+|layer lines?|layer adhesion|warping|shrinkage|elephant'?s foot|snap[- ]fits?|press[- ]fits?|living hinges?|support (material|structures?))\b)
  - match((?i)\b(heat[- ]?set(ting)?|threaded|brass|knurled)\s+inserts?\b|\bnut traps?\b|\bscrew bosses?\b|\b(insert|boss|pocket)\w*\b.{0,30}\bM[2-8](\.5)?\b.{0,40}\b(print\w*|insert)\b)
  - match((?i)\b(drain|vent|escape)\s+holes?\b.{0,60}\b(resin|hollow\w*|cavit\w+|sla)\b|\bhollow\w*\b.{0,40}\b(resin|miniatures?|sla|msla)\b|\bresin\s+(print\w*|model|part|miniature)s?\b.{0,60}\b(hollow\w*|drain\w*|cupping|toleranc\w+|wall|clearance)\b)
  - match((?i)\b(toleranc\w+|clearance|calibration|fit)\s+(test|coupon|tower|gauge)s?\b|\b(holes?|bores?)\b.{0,50}\b(print\w*|come\w*|came)\b.{0,30}\b(small(er)?|tight|undersized?)\b|\bhole compensation\b)
  - match((?i)\b(stl|3mf)\b.{0,40}\b(or|vs\.?|versus|instead of)\b.{0,10}\b(stl|3mf)\b|\b(export\w*|save|send|hand\w*)\b.{0,30}\b(stl|3mf)\b.{0,40}\b(print\w*|slicer)\b|\bslicer\b.{0,40}\b(stl|3mf)\b)
  - match((?i)\b(print|build)\s+orientation\b|\borient\w*\b.{0,40}\b(to (avoid|minimi[sz]e|reduce)|for)\b.{0,30}\b(supports|strength|layer lines?|printing)\b)
---

## Overview

This skill turns a part idea into a file that prints on the first try on an FDM printer (melted filament, built up in layers) or a resin printer (cured liquid, built up in layers). It ends at a print-ready file: no slicing, no printer control. Every number below is for a 0.4 mm nozzle or a 100 micron resin layer. A figure with a named source in References is published guidance. A figure marked "starting value" has no source here: confirm it with the coupon or a test print. Vendor guides disagree by 2x on several values, so a part with a tight fit gets a test print before the final one.

## Mental model

A printer is not a CAD kernel. Holes print smaller than drawn, layers are the weak plane, and unsupported surfaces sag. Decide process, material, nozzle, layer height and print orientation before dimensioning, because every rule below depends on them.

When the user cannot be asked, assume FDM, 0.4 mm nozzle, PLA, 0.2 mm layers, millimetres, and say so.

## Rules

### FDM geometry

| Feature | Rule |
|---|---|
| Wall | One perimeter is about 0.45 mm. Design walls as whole multiples: 0.9, 1.35, 1.8 mm. Thinner than one perimeter does not print. Functional walls 1.2 mm or more (three perimeters). |
| Pin or post | Under 5 mm diameter is weak: add a fillet at the base (Hubs). Under 2 mm is fragile (starting value). |
| Overhang | 45 degrees from vertical prints clean; 45 to 60 degrees depends on cooling. Chamfer, do not fillet, bottom edges. Put a 45 degree chamfer on every edge that touches the bed. |
| Bridge | Under 5 mm spans without sag marks. Longer spans sag: split them, add a sacrificial layer, or accept supports. |
| Horizontal hole | Round holes on a horizontal axis sag at the top. Model a teardrop or diamond. |
| Hole size | Printed holes come out about 0.2 to 0.3 mm small (CNC Kitchen measured 0.25 mm on a 4.0 mm hole). Add 0.2 mm to the diameter for holes you do not drill. Under 2 mm, drill after printing. |
| Facets | STL approximates circles with flat segments that cut inside the circle. Export holes with 64 or more segments (error at 5 mm radius: 0.006 mm). |
| Text and ribs | Starting value: stroke 0.5 mm or wider, 0.5 to 1 mm deep. Print a test word first. |
| Strength | Parts break between layers. Run layer lines along the load, and keep clip and hook bending lengths in the layer plane. Get stiffness from wall and top/bottom counts in the slicer, not from cores modelled in CAD. |

### Clearance per fit

Gap per side between two printed surfaces, 0.4 mm nozzle. Prusa states a printer is accurate to about 0.2 mm and suggests 0.3 mm or more as a first value for movable parts. The table is starting values with no source: the coupon decides.

| Fit | Gap per side |
|---|---|
| Press | 0 to 0.1 mm |
| Snug, locating | 0.1 to 0.2 mm |
| Sliding | 0.2 to 0.4 mm |
| Print-in-place hinge or joint | 0.3 to 0.5 mm |

One clearance value for every fit is the common mistake. Fit depends on orientation, size and material, so print the coupon from the script `tolerance_coupon.py`, listed under Skill Resources (plate with five hole sizes plus a pin; run it by its absolute path with `uv run` from an empty directory, it needs Python 3.12 and downloads build123d 0.15.0, and it writes `coupon_plate.stl` and `coupon_pin.stl`) and read off which hole the pin enters with the wanted feel. Put the result back into the model as a named constant.

### Threads and inserts

- Starting values, test one thread first: printed threads from M6 and larger, on a vertical axis, because a horizontal threaded hole tends to print egg-shaped. Below M6, use a heat-set insert or a self-tapping screw into an undersized hole. Add a lead-in of about 1 mm.
- Heat-set inserts (brass, melted into the part with a soldering iron). Hole sizes differ by insert maker, so take the hole diameter from the datasheet of the inserts actually bought and print a test boss.
- Measured for M3 (CNC Kitchen, PLA): the package says 4.0 mm, but printed holes come out about 0.25 mm small, and 4.2 mm in the CAD model worked best. Model M3 at 4.2 mm. For other sizes start from the datasheet hole plus 0.2 mm. A hole equal to the insert outer diameter lets the insert spin out.
- Starting values, test in scrap: depth is insert length plus 1.5 mm, a 0.5 mm by 45 degree entry chamfer, at least 2 mm of plastic around the hole, 3 to 4 perimeters through the boss. CNC Kitchen pressed M3 inserts at 240 C on PLA; for other materials use the insert maker's temperature and confirm in scrap.

### Resin

Formlabs Form 4L page. The design rules (wall, hole, gap, overhang, drain) were developed with Grey V4 at 100 microns; only the tolerance figures use Grey V5. Other resins and printers differ; check their sheet.

| Feature | Rule |
|---|---|
| Wall | 0.2 mm is the floor (supported or not); thin supported walls warp from peel forces. A hollow shell of 2 mm is the usual starting wall. |
| Hole | 0.5 mm minimum; smaller holes close. |
| Gap between parts | 0.4 mm or more, or they fuse. |
| Unsupported overhang | 5 mm long at most, 10 degrees or more above level. |
| Tolerance | 1 to 30 mm features: 0.15 percent, not below 0.02 mm. 31 to 80 mm: 0.3 percent, not below 0.06 mm. |

A sealed cavity traps uncured resin and can burst the print through suction (cupping). Hollow a solid only with drain holes: 0.75 mm is the Formlabs minimum (the printed result was 0.95 mm); older Formlabs guides used 2.5 to 3.5 mm. Cut at least two so air can enter, one at the lowest point in the print orientation.

### File handoff

- Prefer 3MF: it stores units (millimetre) and several objects, and is ISO/IEC 25422:2025. STL has no units, so a slicer reads it as millimetres. Export in millimetres and compare the bounding box with the stated size.
- Keep the STL from OpenSCAD's Manifold backend out of the pipeline when 3MF is possible: STL export loses topology (OpenSCAD maintainers, issue 6165).
- CadQuery exports 3MF at a tolerance of 0.1 mm by default, 100 times coarser than its STL default of 0.001 mm. Pass a tolerance explicitly.
- One part per file unless the 3MF holds an assembly. Save under `./model-out/<slug>/`.

### Splitting a part larger than the build volume

Starting values, not from a vendor source: cut on a flat plane so each half lies flat on the bed, and put the cut where the part carries the least load. Join with alignment pins or keys printed on one half and holes on the other. Take the pin-to-hole gap from the clearance coupon, and glue or screw the halves together. Print the two halves and test the fit before printing the full set.

### Printability check before handoff

Numbers first, then eyes. Run `uv run` on the script `check_print.py`, listed under Skill Resources (run by that absolute path): `check_print.py part.3mf 1.2`. The second argument is the minimum wall in mm, a third sets the overhang angle, and `--wall-samples N` sets how many surface points are tested (default 2000). It prints extents, watertight flag, volume, body count, downward-facing area steeper than the limit, and the thinnest wall found by casting rays from the sampled surface points. It exits 1 on an open mesh, several bodies, thin walls, or when no ray hits an opposite surface. The wall result is the minimum over a sample: a small thin feature can fall between samples, so a PASS is not proof. Raise `--wall-samples` for small parts and look at the images.

- Watertight false: the file has holes. Volume and wall numbers are unreliable then; repair first.
- Bodies above 1: either loose parts or a sealed cavity (a hollow box reads as 2 bodies, Euler number 4). Resin needs drain holes; FDM needs the cavity intended.
- Overhang area above 0 is a report, not a failure: confirm each area is a chamfer, a teardrop, a bridge under 5 mm, or intended support.
- Render the part in its print orientation from two angles, open the images, and look for a hanging roof, a thin tower, a fillet on a bed edge.

## Examples

Hole on a horizontal axis, tight fit:

- Bad: round 3.0 mm hole for an M3 screw, no compensation. The top sags and the screw binds.
- Good: 3.4 mm teardrop hole, point up at 45 degrees.

Sliding lid:

- Bad: lid and box both 40.0 mm, gap 0.1 mm "to be tight". Prints fused.
- Good: 0.25 mm per side, from the coupon, as one named constant.

Insert boss:

- Bad: M3 insert, hole 4.6 mm (the knurl diameter), wall 1 mm. The insert spins and the wall splits.
- Good: 4.2 mm hole, 7.2 mm deep for a 5.7 mm long insert, a boss at least 8.2 mm across (2 mm of plastic around the hole).

## Checklist

- [ ] Process, material, nozzle, layer height, units and print orientation stated.
- [ ] Walls at whole multiples of 0.45 mm and at the minimum or above for the process.
- [ ] Fit clearances differ by fit type, and tight fits came from a coupon.
- [ ] No unsupported overhang over 45 degrees; bed edges chamfered, not filleted.
- [ ] Holes compensated or marked to drill; insert holes at 4.2 mm for M3.
- [ ] Resin cavities have drain holes of 0.75 mm or more.
- [ ] 3MF (or STL in millimetres) saved, bounding box matches the stated size.
- [ ] The check script printed PASS, or each failure is explained; images were opened and looked at.

## References

- Prusa: Modeling with 3D printing in mind (perimeters, 0.2 and 0.3 mm accuracy), help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135
- Hubs: How to design parts for FDM (45 degrees, 5 mm bridge, 5 mm pin), hubs.com/knowledge-base/how-design-parts-fdm-3d-printing
- CNC Kitchen: Are our heat-set insert datasheets wrong? (M3 hole 4.0 versus 4.2 mm), cnckitchen.com/blog/are-our-heat-set-insert-datasheets-wrong
- Formlabs: Design specifications for 3D models, Form 4L, formlabs.com/global/support/Design-specifications-for-3D-models-Form-4L-generation
- 3MF Consortium: 3mf.io/what-is-3mf
- Scripts: `check_print.py` and `tolerance_coupon.py`, listed under Skill Resources