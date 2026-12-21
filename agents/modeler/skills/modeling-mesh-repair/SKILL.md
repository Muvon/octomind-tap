---
name: modeling-mesh-repair
title: "STL Repair, Mesh Conversion and Lithophane STL"
description: "Repairs STL files, converts STEP to STL, OBJ, 3MF or PLY, decimates meshes, makes lithophane and image to STL files. Use for broken or wrong-scale meshes."
license: Apache-2.0
compatibility: "Requires: uv with Python 3.12 (trimesh, manifold3d, pymeshlab, Pillow). Optional: assimp and admesh from Homebrew or apt, FreeCAD. macOS/Linux."
rules:
  - match((?i)\b(repair|fix|heal|mend|clean ?up)\b.{0,30}\b(stl|3mf|\.obj|\.ply|non-?manifold|(broken|holey|damaged|corrupt\w*|leaky|open|bad)\s+(mesh|stl|3d model)))
  - match((?i)\bnon-?manifold\b.{0,20}\b(edges?|geometry|mesh|faces?|vertices|stl|model)\b|\bmake\b.{0,25}\bwatertight\b|\b(mesh|stl|model|solid)\b.{0,30}\b(is(n't| not)|not|isnt)\s+watertight\b|\bwatertight\b.{0,20}\b(mesh|stl|check)\b)
  - match((?i)\b(stl|step|stp|3mf|ply|obj|fbx|dae)\b[^.\n]{0,15}\b(to|into)\s+(?:an?\s+|the\s+)?\.?(stl|step|stp|3mf|ply|obj|fbx|dae)\b(?!\s+(?:through|over|into|by|out))|\b(stl|step|stp|3mf|ply)\b[^.\n]{0,15}\b(to|into)\b[^.\n]{0,10}\bglb\b)
  - match((?i)\blithophanes?\b|\b(image|photo|picture|png|jpe?g|heightmap)\b.{0,15}\b(to|into)\b.{0,10}\bstl\b)
  - match((?i)\b(decimate|decimation|simplify|reduce|shrink)\b.{0,30}\b(stl|\.obj|\.ply|3mf|scan|triangle count|face count)\b|\bquadric (edge collapse|decimation)\b)
  - match((?i)\b(trimesh|pymeshlab|meshlab|manifold3d|admesh|assimp)\b)
  - match((?i)\b(stl|3mf|\.obj)\b.{0,40}\b(too (big|small|large)|wrong (scale|size|units?)|tiny|huge|in (inches|meters))\b)
---

## Overview

A mesh file is a list of triangles. This skill inspects, repairs and converts meshes from the shell: fixing an STL that a slicer rejects, going between STEP, STL, OBJ, 3MF, PLY and GLB, reducing triangle counts, and turning an image into a lithophane STL. It ends with a before/after table of measured numbers, not a statement that the file looks fine. Work in `./model-out/<slug>/`: keep the untouched input in `original/`, write results beside it.

A solid mesh is watertight (every edge is shared by exactly two triangles), consistently wound (triangle corners run counter-clockwise seen from outside), and has positive volume. A viewer shows holes, flipped faces and overlapping bodies as a normal-looking model, so only measurements settle it.

## Mental model

- STL stores triangles only: no units, no colours, no shared vertices. Loading welds identical vertices. Loaded without welding, a box of 8 corners reads as 36 vertices and not watertight.
- Every repair step changes the shape. Keep the original, repair in a fixed order, and report what moved.
- Repair is for a mesh whose source is gone. If a script or CAD file produced the STL, regenerate from it with a tighter overlap or export setting instead of patching the output. OpenSCAD maintainers advise 3MF or OBJ over STL when topology matters (OpenSCAD issue 6165).
- Scans and AI-generated meshes with holes and self-intersections everywhere are rebuilt (see Rebuild a scan), not repaired.

## Rules

Run Python through uv with pinned versions. The script `mesh_repair.py`, listed under Skill Resources (run by that absolute path), does the steps below and prints JSON. `--faces` needs fast-simplification:

```bash
uv run --python 3.12 --with 'trimesh[easy]==5.2.5' --with manifold3d==4.0.0 \
  python <path of mesh_repair.py> check model-out/<slug>/original/part.stl
uv run --python 3.12 --with 'trimesh[easy]==5.2.5' --with manifold3d==4.0.0 \
  --with fast-simplification==0.2.0 python <path of mesh_repair.py> fix in.stl out.stl [--faces 50000] [--drop-small 0.01]
```

### Diagnose

Report faces, bodies, extents, open edges (used by one triangle), non-manifold edges (used by three or more), degenerate faces, duplicate faces, volume, and whether manifold3d accepts the mesh. manifold3d raises on open or inconsistently wound meshes, which makes it a strict final gate. It accepts an inside-out mesh and reports negative volume, so test volume > 0 too.

Traps:
- Two overlapping closed boxes are watertight, report is_volume true and have two bodies. Their summed volume 2000 exceeds the union 1500. Check overlap with the self-intersection filter below, or compare summed body volume to the boolean union volume.
- Volume and normals of an open mesh are numbers, not measurements. Read watertight first.
- Units: STL has none. Compare extents with the size the user states. A factor near 25.4 means inches, 1000 or 0.001 means metres or micrometres. Ask or state the assumption in the report.
- Several bodies can be right (an assembly). List body sizes and drop only debris, only on request or after naming it.

### Repair order

1. Weld vertices, delete degenerate and duplicate faces, delete unreferenced vertices. Vertices that miss by more than float rounding stay unwelded: a 20 mm sphere with 0.0001 mm jitter per triangle loaded with 960 open edges at 954 vertices. Weld with the pymeshlab close-vertices filter and an absolute threshold of a few thousandths of a millimetre (0.001 closed it, 162 vertices); a percentage threshold of 0.01 did not.
2. Remove debris bodies (`--drop-small 0.01` keeps bodies with at least 1% of the largest body's area).
3. Fix winding before filling holes.
4. Fill holes. trimesh closes only small ones: a 44-edge hole stayed open with and without the fan option. For bigger holes use pymeshlab, whose hole filter has a size limit in edges that defaults to 30, so raise it.
5. Fix normals and inversion once the mesh is closed.
6. Verify with the numbers. Decimate only after this passes.

When the script still fails, or edges are shared by three triangles, escalate to pymeshlab (GPL-3.0; Python 3.12, `--with pymeshlab==2025.7.post1`). Order matters: orienting faces coherently raises an error while non-manifold edges remain.

```python
import pymeshlab as pm
ms = pm.MeshSet(); ms.load_new_mesh("in.stl")
ms.meshing_merge_close_vertices(threshold=pm.PureValue(0.001))  # model units, here mm
ms.meshing_remove_duplicate_faces(); ms.meshing_remove_null_faces()
ms.meshing_repair_non_manifold_edges(method="Remove Faces")
ms.meshing_close_holes(maxholesize=100)
ms.meshing_re_orient_faces_coherently()
ms.compute_selection_by_self_intersections_per_face()
print(ms.current_mesh().selected_face_number(), "self-intersecting faces")
ms.save_current_mesh("out.stl")
```

Self-intersecting faces above zero mean a closed mesh that is still not printable. Report the count and the region, and remesh or rebuild. admesh (`admesh -b out.stl in.stl`, checks all on by default; development has stopped) and `assimp` are alternatives, not needed when the above passes.

### Rebuild a scan

Screened Poisson reconstruction in pymeshlab builds a new closed surface from the points and normals. A sphere with every seventh face removed came back as 7,976 faces, watertight, winding consistent, volume 4179 against 4189 exact. Surface detail smooths, so compare volume and extents with the source:

```python
ms.load_new_mesh("holey.stl")
ms.compute_normal_for_point_clouds()
ms.generate_surface_reconstruction_screened_poisson(depth=8)
ms.save_current_mesh("rebuilt.stl")
```

### Split with a plane

Cut a closed mesh and cap the cut so each half stays a solid. A 20x30x10 box cut at z=0 gave a watertight half of volume 3000 and extents 20x30x5. Run again with the normal reversed for the other half.

```python
half = mesh.slice_plane([0, 0, 0], [0, 0, 1], cap=True)  # keeps the +Z side
```

### Decimate

`mesh.simplify_quadric_decimation(face_count=N)` (trimesh with fast-simplification) took an icosphere from 20,480 to 2,000 faces, stayed watertight and lost 0.2% volume. Set a deviation budget from the smallest feature that matters, measure the maximum distance from the simplified surface to the original (the script's `--faces` does, as `decimation_max_deviation`, in model units), and reject the result when it exceeds the budget or watertight turns false. Decimate a copy; the lost detail does not return.

### Convert

| Format | Carries | Trap |
|---|---|---|
| STL | triangles | no units; binary box 684 bytes, ASCII 1469 as written by trimesh |
| OBJ, PLY | triangles; PLY adds vertex colours | no units |
| 3MF | triangles, units, several parts | trimesh writes millimetre; loads as a scene |
| GLB | triangles, materials | metres, Y up |

- trimesh returns a scene for 3MF and GLB. Use `trimesh.load(path, force="mesh")` to merge the parts; materials are dropped.
- STL in millimetres, Z up, to GLB: scale by 0.001 and rotate -90 degrees about X, or a 20 mm part arrives as 20 m. Done with `m.apply_scale(0.001)` and `m.apply_transform(trimesh.transformations.rotation_matrix(-np.pi/2, [1, 0, 0]))`; verified extents [0.02, 0.01, 0.03] for a 20x30x10 box.
- trimesh reads no FBX and no STEP. For FBX use `assimp export in.fbx out.obj` (`assimp listexport` shows format ids); then run the check on the result.
- Re-run the check after every conversion and compare faces and volume with the source.

### STEP to STL

Export with a stated tolerance and measure the cost. A 20x30x10 mm block with a hole and 2 mm fillets, exported with build123d 0.15.0 (`export_stl(shape, path, tolerance=, angular_tolerance=)`, defaults 0.001 mm and 0.1 rad):

| tolerance | faces | volume error vs exact |
|---|---|---|
| 0.001 | 1032 | +0.003% |
| 0.1 | 232 | +0.06% |
| 1.0 | 132 | +0.3% |

Pick the coarsest tolerance that fits the deviation budget. Export each tolerance in its own Python process: in one process, a later coarser export reused the first, finer triangulation. CadQuery's 3MF and AMF exports default to 0.1 and 0.1, coarser than its STL default. Export one STL per part. STEP carries units, STL does not, so export millimetres and state it.

### STL to STEP

A mesh does not turn back into the clean surfaces it came from. Say so before starting, then offer what exists:

- Faceted STEP: one B-rep face per triangle. FreeCAD builds it (Part, create shape from mesh with sewing for small gaps, convert to solid, refine shape to merge coplanar triangles). It needs a closed mesh, is heavy, keeps curves faceted and has no holes, fillets or history to edit. Good for viewing, fit checks and mating; poor for editing. Not executed here.
- Remodel: measure the mesh (extents, cross-sections with `mesh.section(plane_origin=..., plane_normal=...)`, hole diameters), rebuild the part in CAD code, then compare the rebuilt STL with the original: volume and maximum surface distance. Use this when the user will edit, machine or tolerance the part.
- Don't use build123d `import_stl` for this. It returns one Face, and its STEP export re-imported with zero faces.

### Image to STL (lithophane)

A lithophane is a thin plate whose thickness encodes brightness: dark pixels thick, bright pixels thin, lit from behind. Run the script `heightmap_to_stl.py`, listed under Skill Resources (run by that absolute path):

```bash
uv run --python 3.12 --with numpy==2.5.5 --with pillow==13.0.0 --with trimesh==5.2.5 \
  python <path of heightmap_to_stl.py> photo.jpg out.stl --width-mm 100
```

Defaults follow what generators and vendor guides use: 0.8 mm brightest, 3.0 mm darkest and border, 2 mm border, 0.25 mm grid (4 points per mm; finer only grows the file). Faces are about 4 x (width/pitch) x (height/pitch): 100 x 150 mm at 0.25 gives roughly 960,000. The same guides print it upright in white PLA with 0.08 to 0.12 mm layers and 100% infill. Thickness below about 0.6 mm risks holes. The image reads correctly from the +Z side; add `--mirror` when the flat side faces the viewer. Report the sampled z at a known dark and a known bright pixel to prove orientation, and the closed-solid check, which the script asserts.

## Examples

Bad: the STL opens in a viewer, so report it fixed. Good: run check, then report `open_edges 6 -> 0, watertight false -> true, volume 4144.6 -> 4152.7, bodies 3 -> 1, accepted_by_manifold3d false -> true`, and name the faces removed.

Bad: `trimesh.load("part.stl").volume` quoted as the part volume while watertight is false. Good: repair, pass the gate, then quote the volume.

Bad: convert STL to GLB and hand it over. Good: scale 0.001, rotate to Y up, reload, and confirm extents in metres.

## Checklist

- [ ] Original kept untouched under `original/`; output paths named.
- [ ] Before and after reports show watertight, winding, open and non-manifold edges, volume, bodies, extents.
- [ ] Final volume is positive and manifold3d accepts the mesh.
- [ ] Self-intersection count reported when the mesh came from a scan, AI model or boolean.
- [ ] Units and scale stated; extents match the size the user gave.
- [ ] Decimation deviation measured against a stated budget.
- [ ] STL to STEP request answered with the limits and the chosen route.
- [ ] Anything not run (FreeCAD, assimp, admesh) marked unverified.

## Composition / References

- The scripts `mesh_repair.py` and `heightmap_to_stl.py`, listed under Skill Resources.
- trimesh repair functions: https://trimesh.org/trimesh.repair.html
- pymeshlab filters: https://pymeshlab.readthedocs.io/en/latest/filter_list.html
- admesh options: https://github.com/admesh/admesh (admesh-doc.txt)
- FreeCAD shape from mesh: https://wiki.freecad.org/Part_ShapeFromMesh
- 3MF format: https://3mf.io/what-is-3mf/
