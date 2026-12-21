---
name: modeling-cad-code
title: "Parametric CAD in Code: build123d, CadQuery, OpenSCAD"
description: "Writes parametric CAD as code (build123d, CadQuery, OpenSCAD): AI CAD and text-to-CAD parts, STEP/STL/3MF export, verified by numbers and renders."
license: Apache-2.0
compatibility: "Requires: uv with Python 3.12 for build123d 0.15.0 (CadQuery 2.8.0 needs 3.11+); OpenSCAD CLI only for .scad work. macOS/Linux."
capabilities: cad
rules:
  - match((?i)\b(openscad|cadquery|build123d)\b|\.scad\b)
  - match((?i)\b(text|prompt|sentence|description)[- ]to[- ]cad\b|\bai[- ]cad\b|\bcad\s+(as|in|from)\s+(code|python|a script)\b)
  - match((?i)\bparametric\s+(cad|parts?|enclosures?|brackets?|boxes|housings?|mounts?)\b)
  - match((?i)\b(fillets?|chamfers?)\b.{0,40}\b(fail\w*|errors?|too (large|big)|radius|edges?)\b|\bBRep_API\b)
  - match((?i)\b(write|generate|code|script|design|make|build)\b.{0,60}\b(bracket|enclosure|housing|standoff|flange|spacer|gear|mount|adapter)\b.{0,60}\b(step file|\.step|in python|in code|from code|by code|with code)\b)
---

## Overview

A request such as "a 60 x 40 x 20 mm case with four 4 mm holes and rounded corners" becomes a script that builds the solid from named parameters, plus proof that the result is right. The default is build123d (Python on the OpenCascade kernel: exact curved surfaces, STEP output). Use CadQuery when the user already has CadQuery code. Use OpenSCAD when the user asks for it or supplies a .scad file; it produces meshes only, so there is no STEP and no fillet.

The deliverable is the script, the exported files and a verification report, all in ./model-out/<slug>/. The script is the source of truth: after any change, re-run it end to end and regenerate every export. Never edit an exported file by hand.

## Mental model

Code that runs is not code that is right. Three things go wrong separately: the kernel shape (an invalid solid), the exported mesh (open edges, flipped faces, two bodies) and the design (wrong size, wrong axis, wrong place). Numbers computed from the parameters catch the first two and most of the third. A render that you open and look at catches wrong shape and orientation. Neither replaces the other: a render of a hollow or open mesh looks fine, and numbers pass on a part rotated onto the wrong axis.

Order of work: parameters, base solid, large features, small features, fillets and chamfers, in-script asserts, export, mesh check on the exported file, render, look at the render.

## Rules

Parameters first
- One block at the top: every dimension a named number, in millimetres, unit stated in a comment. Derived values are computed from the parameters. No bare dimensions below the block.
- Assert the design constraints next to the parameters (wall thickness against the smallest dimension, hole against pitch). If the request leaves a dimension open, pick a value, name it in the block and say so in the answer.
- Z is up. Check the bounding box after placing anything on an XZ or YZ plane: wrong workplane is a common error.

Modelling order
- Base solid, then large cuts and additions, then small features (holes, text), then fillet and chamfer last. A fillet needs the faces around its edge, and every later cut can destroy those faces or the edge selection.
- Build a lid, a body or any second part as its own solid. Assert that they do not interfere: build123d `(lid & body).volume < 0.001` (an empty intersection returns a part of volume 0).
- If a sweep, loft or twisted extrude fails, report the failed feature. Do not quietly replace it with a plain extrude, and do not delete an assert to make a script pass.

Selectors that survive topology changes
- Never index an unsorted list (`part.edges()[3]`); the order changes when an earlier step changes. In build123d sort or filter: `faces().sort_by(Axis.Z)[-1]`, `edges().filter_by(Axis.Z)`. In CadQuery use string selectors (`faces(">Z")`, `edges("|Z")`).
- Select again after every operation that changes topology. Never keep an edge list across a cut.
- CadQuery `|Z` on a cylinder returns only its seam line, not the circles (checked on 2.8.0); circles come from `%CIRCLE`. `>Z` is by normal direction, `>>Z` by centre.
- build123d: a sketch is drawn flat in its own XY and then placed; `Plane(face)` picks an arbitrary X axis, so pass `x_dir`; extrude follows the sketch normal, so a negative amount cuts into the part; a sketch outline must be closed before it becomes a face.

Fillet and chamfer
- A fillet cannot be wider than the material next to the edge. build123d: `part.max_fillet(edges, max_iterations=30)` returns the largest working radius (19.95 mm for the four top edges of a 60 x 40 x 20 box, checked on 0.15.0). CadQuery gives only `BRep_API: command not done`, with no edge or radius named.
- Fillet one edge group at a time and check `is_valid` after each. On failure reduce the radius below the limit, or switch to a chamfer. Check wall thickness against the radius first: two R3 fillets do not fit in a 4 mm wall, and the error names neither edge nor radius (ModelRift comparison, linked under References).

Silent wrong geometry
- A fuse of disjoint parts, or parts touching at one point, returns two solids with no error (build123d 0.15.0, checked). Assert `len(part.solids()) == 1`.
- Overlap joined parts by a small amount (0.01 mm is the OpenSCAD manual's value) rather than leaving them face to face. A published comparison saw a CadQuery union silently drop a core cylinder because the thread root sat exactly on the core radius (single report, not replicated); the volume assert below catches it.
- Compute the expected volume from the parameters and compare, tolerance 0.5% for kernel shapes. Also assert the bounding box against the stated size, and the count of features (cylindrical faces for holes).
- build123d `+`, `-` and `&` keep the label and colour of the left operand and drop those of the right one; the children of a Compound are dropped (checked on 0.15.0). Set label and colour on the result of a boolean, not before it.

Units, tolerance, formats

| Format | Use it for | Rules |
|---|---|---|
| STEP | handing the part to other CAD | exact surfaces, keeps labels and colours; millimetres by default; CadQuery wants `.step`: a `.stp` name raises "Unknown extensions" unless the type is passed |
| STL | slicers, mesh tools | triangles only, no units: write millimetres and say so; one part per file |
| 3MF | multi-part or coloured output, OpenSCAD output | carries units, colours and parts; ISO/IEC 25422:2025 |

- Always pass the mesh tolerance. build123d `export_stl` defaults to 0.001 mm and 0.1 rad. CadQuery 2.8.0 `exporters.export` has a default of 0.1 mm and 0.1 rad in its signature for every mesh format (its docs page says 0.001 for STL): that visibly facets small holes. Start at `tolerance=0.01`; lower it only if the facets show, since triangle count rises.
- CadQuery export has `unit` (the unit of the geometry) and `outputUnit` (the unit in the file header). Leave both at MM unless the user states another unit.

Screw holes (metric, coarse thread; ISO 273 medium clearance, tap drill = diameter minus pitch)

| Screw | Pitch | Tap drill | Clearance hole |
|---|---|---|---|
| M2 | 0.40 | 1.6 | 2.4 |
| M2.5 | 0.45 | 2.05 | 2.9 |
| M3 | 0.50 | 2.5 | 3.4 |
| M4 | 0.70 | 3.3 | 4.5 |
| M5 | 0.80 | 4.2 | 5.5 |
| M6 | 1.00 | 5.0 | 6.6 |
| M8 | 1.25 | 6.8 | 9.0 |

- Millimetres; the table is for drilled metal. A printed or milled hole may need a different size: start from these values and test a trial print.

OpenSCAD
- Set `$fn` once, globally. Declare units and parameters at the top, and use `assert(condition, "message")` for the design constraints: `echo` only prints, and an illegal operation returns `undef` without an error.
- Extend every cutter past the faces it cuts by an epsilon (0.01) on each side. Coincident faces in a difference are undefined behaviour.
- Run `openscad -o part.stl part.scad`, `-D 'hole_d=5'` overrides a parameter, and `openscad -o part.3mf part.scad` writes 3MF. Treat a WARNING in the log, zero volume or a non-manifold result as a failure. The stable release (2021.01, January 2021) has only the slow CGAL engine; a newer build lists `--backend` in `openscad --help`, and `--backend=manifold` is the fast engine. With Manifold, the maintainers advise 3MF or OBJ over STL (openscad issue 6165).
- The same comparison saw the Manifold backend report `Status: NoError` for an STL with 4 non-manifold edges and 60 zero-area triangles. Run the mesh check on every OpenSCAD export.

Verification
- Run the script with a pinned environment: `uv run --python 3.12 --with build123d==0.15.0 python part.py`. CadQuery: `--with cadquery==2.8.0`. If the session offers a persistent CAD session that renders and measures, use it for the feature-by-feature loop, then still run the final script.
- Check the exported STL, not only the kernel object: watertight, consistent winding, one body, signed volume against the expected value, extents against the stated size. The script `check_stl.py`, listed under Skill Resources (run by that absolute path), does this and exits 1 on failure: `uv run --python 3.12 --with trimesh==5.2.5 --with scipy==1.18.1 python <path>/check_stl.py part.stl --volume <mm3> --bbox <x> <y> <z>`.
- Render four views to a PNG with the script `render_stl_views.py`, listed under Skill Resources: `uv run --python 3.12 --with trimesh==5.2.5 --with matplotlib==3.11.2 python <path>/render_stl_views.py part.stl views.png`. Open the image and compare it with the request: shape, orientation, hole positions, which side faces up. For an internal cavity, also export a cut-away (the part minus half a box) and render that. Painter's-order artefacts show up as stray dark triangles on large flat faces; trust the numbers for fine detail.

## Examples

Fillet failure. Bad: `fillet(part.edges(), 3)` on a 4 mm wall, error with no cause. Good: `limit = part.max_fillet(edges, max_iterations=30)`; use a radius with margin below it, such as `min(3, 0.9 * limit)`, or a chamfer when it is smaller than the design needs.

Brittle selection. Bad: `part.edges()[7]` as the edge to round. Good: `part.edges().filter_by(Axis.Z)`, selected again after the last cut.

Numbers from parameters (the 60 x 40 x 20 case with four holes and R3 corners):
```python
expected = (length * width * height
            - hole_count * math.pi * (hole_d / 2) ** 2 * height
            - 4 * corner_r**2 * (1 - math.pi / 4) * height)  # 46840.2 mm3; kernel 46840.18, STL 46840.37
```

## Checklist

- [ ] Parameters in one block, millimetres, constraints asserted.
- [ ] Fillets and chamfers come last; each radius is below the max_fillet limit.
- [ ] No unsorted index selection; selections redone after each topology change.
- [ ] Asserts: one solid, valid, volume against the closed form, bounding box, feature counts.
- [ ] Exports written with an explicit tolerance and the unit stated.
- [ ] Mesh check exits 0 on the exported file.
- [ ] Four-view render opened and compared with the request.
- [ ] Script, exports, check output and render saved under ./model-out/<slug>/.
- [ ] Anything not verified (for example no OpenSCAD binary available) is said so.

## References

- references/verify-recipes.md: a full build123d part script, CadQuery and OpenSCAD equivalents. The mesh check and render scripts are listed under Skill Resources.
- build123d FAQ (fillets, selection, export): https://build123d.readthedocs.io/en/v0.15.0/how_to/faq.html
- ModelRift, CadQuery vs OpenSCAD for AI-generated parts (fillet, tangent union and Manifold findings): https://modelrift.com/blog/cadquery-vs-openscad/
- Metric tap drill and ISO 273 clearance chart: https://cncfirst.com/metric-thread-chart/
- CadQuery selectors and import/export: https://cadquery.readthedocs.io/en/latest/selectors.html, https://cadquery.readthedocs.io/en/latest/importexport.html
- OpenSCAD command line: https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Using_OpenSCAD_in_a_command_line_environment; tips and epsilon overlap: https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Tips_and_Tricks; Manifold and STL: https://github.com/openscad/openscad/issues/6165
