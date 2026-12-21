---
name: modeling-blender
title: "Blender Python, Headless Renders and Game Export"
description: "Blender 3D scripting with bpy: headless runs or a live Blender MCP session, checked renders, version-safe code, FBX/glTF export to Unity, Unreal, Godot."
license: Apache-2.0
compatibility: "Requires: Blender 4.0 or newer on PATH (tested on 5.3.1) or a running session with a Blender MCP add-on; python3 for checks. macOS/Linux/Windows."
capabilities: blender
rules:
  - content(bpy)
  - match((?i)\bblender\b.{0,40}\b(python|headless|add-?ons?|mcp|modifiers?|geometry nodes|scene|viewport)\b)
  - match((?i)\b(python|headless|scripted)\b.{0,30}\bblender\b|\b(write|run|generate|automate)\b.{0,30}\bblender\b.{0,20}\b(scripts?|macros?|batch)\b)
  - match((?i)\b(blender mcp|blender ai|ai blender)\b|\.blend\b)
  - match((?i)\b(export|convert|bring|move)\b.{0,40}\bblender\b.{0,50}\b(unity|unreal|godot|fbx|gltf|glb|stl|obj|3mf)\b|\b(unity|unreal|godot)\b.{0,40}\bfrom blender\b)
---

## Overview

Build and check 3D scenes in Blender with Python: headless batch runs (`blender --background --python`), edits in a live Blender session through a Blender MCP add-on, renders for visual checks, and FBX or glTF export that imports into Unity, Unreal or Godot at the right scale and orientation. Artifacts go under `./model-out/<slug>/`: `build.py`, `scene.blend`, `verify.json`, `renders/*.png`, the exports.

Out of scope: slicing, parametric CAD, glTF size optimization for the web, mesh repair outside Blender.

## Mental model

A Blender script edits a data graph (`bpy.data`: objects, meshes, materials). Operators (`bpy.ops`) replay UI actions: they read the current context (active object, mode, area) and return only a status set. Headless Blender has no window, so `bpy.context.area` is `None` and any operator that needs a viewport fails its poll check with "context is incorrect". Write data-API code that names every object explicitly, then prove the result with numbers and a rendered image you open. A script that exits 0 proves nothing.

## Rules

### Run mode

- Headless: `blender --background --factory-startup --python-exit-code 1 --python build.py -- --out ./model-out/<slug>`. Without `--python-exit-code` a Python exception does not change the exit code (the manual: zero disables). Options run in the order given, so put it before `--python`. Script arguments come after `--`: `sys.argv[sys.argv.index("--") + 1:]`. `--factory-startup` ignores the user's startup file and add-ons so a run is reproducible; enable a needed add-on with `--addons name`.
- macOS binary if `blender` is not on PATH: `/Applications/Blender.app/Contents/MacOS/Blender`.
- Live session: the add-on runs code inside the user's open scene. Save a copy of the `.blend` first, say what you will change, and keep each call short. Run exports and final renders as headless jobs on that saved copy, so a socket timeout cannot lose them.
- Keep the whole build in `build.py`, starting with `bpy.ops.wm.read_factory_settings(use_empty=True)` so a re-run starts clean. Do not patch a scene by hand and call it done.

### Version

Print `bpy.app.version` first and resolve names at runtime. `hasattr` works for registered properties and returns False for a removed one such as `mesh.use_auto_smooth`; test custom properties with `"key" in obj`. Breaks that bite scripts (Blender release notes, checked against 5.3.1):

| Version | Break |
|---|---|
| 4.0 | `bpy.ops` context-dict argument removed: use `with bpy.context.temp_override(...)`. Principled BSDF inputs renamed (Specular to Specular IOR Level, Transmission to Transmission Weight, Coat to Coat Weight, Emission to Emission Color). `Mesh.calc_normals` removed. |
| 4.1 | `Mesh.use_auto_smooth` and `auto_smooth_angle` removed (AttributeError): use `mesh.shade_smooth()` plus sharp edges. Python 3.11. |
| 4.2 to 4.5 | EEVEE engine id is `BLENDER_EEVEE_NEXT`. |
| 5.0 | `BLENDER_EEVEE` again. `scene['cycles']`-style dict access to registered properties removed. Boolean solver `FAST` renamed `FLOAT`. Legacy Action API removed (`action.fcurves`; slotted actions since 4.4). Many render pass names changed. |

### Data API over operators

- Create meshes with `bpy.data.meshes.new` plus `bmesh`, objects with `bpy.data.objects.new` and `collection.objects.link`. Never rely on `bpy.context.active_object` or "selected" after an operator: hold the reference you created.
- When an operator is unavoidable (UV unwrap, `modifier_apply`, exporters): set `view_layer.objects.active`, call `select_set(True)` on exactly the target, enter the mode it needs, check the returned set is `{'FINISHED'}`, and return to Object mode. A `CANCELLED` result is silent unless you check it.
- View, area and region operators (`view3d.*`, `screen.*`) cannot run headless: guard with `if not bpy.app.background`.
- Never run a loop of operators over `bpy.data.objects` without filtering by type and name: that is how scripts edit every object or every face instead of the selection.

### Mesh data

- Edit-mode data is stale outside Object mode. `obj.data.vertices` keeps the old values until you leave Edit mode (verified: a vertex moved in a `bmesh.from_edit_mesh` bmesh still read the old value until `bmesh.update_edit_mesh` and mode exit). In scripts use a standalone bmesh: `bm.from_mesh(me)` ... `bm.to_mesh(me)` ... `bm.free()`.
- Indexing a bmesh after adding or removing elements raises IndexError until you call `bm.verts.ensure_lookup_table()` (also `faces`, `edges`). Free every bmesh you create.
- Edit faces in bmesh. `MeshPolygon` is for reading, `MeshLoopTriangle` is read-only.

### Transforms, modifiers, normals, units

- Apply scale and rotation before booleans, bevel, UV unwrap and export. Data-API form: `me.transform(obj.matrix_basis); obj.matrix_basis = Matrix.Identity(4)` (only for single-user meshes without children). Unapplied non-uniform scale distorts bevels and UVs.
- Bake modifiers through the evaluated object, not `modifier_apply` (which needs the object active and fails on multi-user data): `bpy.data.meshes.new_from_object(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()))`, assign it to `obj.data`, clear modifiers, remove the old mesh.
- Boolean modifier: set the solver explicitly (`EXACT` or `MANIFOLD`; `FAST` became `FLOAT` in 5.0) and give it closed meshes with applied scale.
- Recalculate normals outward with `bmesh.ops.recalc_face_normals`. A negative signed volume means inside-out; a negative object scale also needs applying.
- Units: set `scene.unit_settings.system = 'METRIC'` and `scale_length = 1.0`; one Blender unit is one metre. Model at real size. Verify by the bounding box in metres, not by what the viewport shows.
- Pivot: put the object origin where the engine or user expects the pivot (base centre for props). Shift the mesh with `me.transform(Matrix.Translation(-offset))` and move the object by `offset`.

### Materials

Use only what survives export: Principled BSDF with base colour, metallic, roughness, normal map (Normal Map node, tangent space, texture set to Non-Color), emission, alpha. Procedural nodes do not export: bake them to images first. Look sockets up by name at runtime, since 4.0 renamed several. glTF packs occlusion, roughness and metallic into the R, G and B channels of one image. Data textures (normal, roughness, metallic, AO) must be Non-Color; colour textures sRGB.

Baking textures from a high-poly to a low-poly mesh (verified on 5.3.1, Cycles, CPU): give the low mesh UVs, add an Image Texture node to its material and make that node active, select the high mesh then the low mesh and leave the low one active, then bake:

```python
scene.render.engine = "CYCLES"; scene.cycles.device = "CPU"
img = bpy.data.images.new("bake_diffuse", 2048, 2048)
node = low.active_material.node_tree.nodes.new("ShaderNodeTexImage")
node.image = img; low.active_material.node_tree.nodes.active = node
bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, use_selected_to_active=True, cage_extrusion=0.1, margin=8)
img.filepath_raw = "bake_diffuse.png"; img.file_format = "PNG"; img.save()
```

For a normal map use `type="NORMAL"` on a new image set to Non-Color. Open the saved image: an all-black result means the cage extrusion is too small or the meshes do not overlap.

### Verify and look

1. Run `scripts/verify_mesh.py` (absolute path listed under Skill Resources) inside Blender: `blender -b scene.blend --python-exit-code 1 --python <path>/verify_mesh.py -- --out verify.json --size 0.4,0.3,0.2`. It reports evaluated, world-space triangle count, open or non-manifold edges, loose vertices, zero-area faces, signed volume, unapplied scale and the overall bounding box in metres, then exits 1 on any failure. Pass `--open-ok` for planes and other open surfaces.
2. Run `scripts/render_views.py` the same way (`-- --out renders --size 768`): front, side, top and three-quarter PNGs with the Workbench engine, which needs no lights or GPU. Open each image and look: missing parts, flipped faces and wrong proportions show in a render, hollow and non-manifold geometry does not. Numbers and image together are the check.
3. Re-import each export and compare it to the scene before delivering: `uv run --with trimesh==5.2.5 python -c "import trimesh; print(trimesh.load('model.glb', force='mesh').extents)"`. glTF is Y-up: a Blender Z height of 0.2 m appears as the Y extent.
4. Purge unused data between runs in one process: `bpy.data.orphans_purge(do_recursive=True)`. Leftovers push new datablocks to names like `bracket.001`, so later lookups by name hit stale data.

### Export for game engines

Always: scale and rotation applied, origin at the intended pivot, Z up in Blender, real-world metres, modifiers baked or exported applied.

glTF/GLB: `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB', export_apply=True)`. `export_apply` defaults to False, so modifiers are silently not exported. `export_yup` is on by default; cameras, lights and tangents are off by default. Quads and n-gons are triangulated on export.

FBX: `bpy.ops.export_scene.fbx(filepath=..., apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', add_leaf_bones=False, use_triangles=True, mesh_smooth_type='FACE')`. Defaults to know: `apply_scale_options` is `FBX_SCALE_NONE`, `add_leaf_bones` is True (extra bones in every rig), `mesh_smooth_type` is `OFF`, `bake_space_transform` is False (it is experimental and breaks with armatures).

| Engine | Format | Naming and import settings | Normal map |
|---|---|---|---|
| Unity | FBX for rigs and animation; glTF (glTFast package) for static props | Confirm scale by importing a 1 m cube and measuring it. Sources disagree on axis settings; the defaults above are the starting point. | OpenGL (+Y) |
| Unreal | FBX (importer uses FBX 2020.2) | Triangulated mesh, pivot at origin. Collision meshes named `UBX_`, `UCP_`, `USP_` or `UCX_` + render mesh name + `_##` (exact name match); box and sphere shapes break under non-uniform scale. Only the first mesh's collision imports from a multi-mesh file. Sockets: `SOCKET_<mesh>_##`. | DirectX (-Y): flip the green channel |
| Godot | glTF/GLB (recommended by the docs) | Name suffixes on objects: `-col`, `-convcol`, `-colonly`, `-convcolonly`, `-noimp`, `-navmesh`. Import dock "Apply Root Scale" bakes scale into the meshes. | OpenGL (+Y) |

UV padding: at 2048 px keep at least 4 px between islands (1 to 2 px leaks across block-compressed 4x4 tiles). `island_margin` is a fraction of UV space: 4 / 2048 = 0.002. Lightmap UVs go in a second UV set, non-overlapping, inside 0 to 1.

### Export for printing

Blender scenes are metres; slicers read STL as millimetres. Export with `bpy.ops.wm.stl_export(filepath=..., global_scale=1000.0, export_selected_objects=True)` (parameters checked on 5.3.1; with the default `global_scale=1.0` a 0.02 m cube lands in the file as 0.02 mm). Then reload the file and compare its extents in mm with the intended size: `uv run --with trimesh==5.2.5 python -c "import trimesh; print(trimesh.load('part.stl', force='mesh').extents)"`. A 20 mm cube must print `[20. 20. 20.]`. The 5.3.1 build has no 3MF exporter among its default operators: convert the STL.

## Examples

Scene skeleton (verified on Blender 5.3.1):

```python
import bpy, bmesh
from mathutils import Matrix
print("blender", bpy.app.version)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system, scene.unit_settings.scale_length = "METRIC", 1.0

me = bpy.data.meshes.new("bracket")
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
obj = bpy.data.objects.new("bracket", me)
scene.collection.objects.link(obj)
obj.scale = (0.4, 0.3, 0.2)
obj.modifiers.new("bevel", "BEVEL").width = 0.01

me.transform(Matrix.Diagonal((*obj.scale, 1.0))); obj.scale = (1, 1, 1)
baked = bpy.data.meshes.new_from_object(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()))
old, obj.data = obj.data, baked
obj.modifiers.clear(); bpy.data.meshes.remove(old)
bpy.ops.wm.save_as_mainfile(filepath="model-out/bracket/scene.blend")
```

Bad: `bpy.ops.mesh.primitive_cube_add(); bpy.ops.object.modifier_apply(modifier="Bevel")` in a headless run: depends on the active object, applies to whatever is active, and returns a status nobody reads.

## Checklist

- [ ] `bpy.app.version` printed; no removed API used for that version.
- [ ] Run with `--python-exit-code 1`; exit code and log read.
- [ ] Scale applied, units metric, bounding box matches the stated size in metres.
- [ ] `verify.json` has `ok: true`, or each failure is explained.
- [ ] Renders from four angles opened and inspected.
- [ ] Export re-imported and its extents compared; engine-specific naming, pivot and normal-map convention applied.
- [ ] Unexecuted or unverified steps (live session, engine import) named in the report.

## References

- Blender Python API gotchas: docs.blender.org/api/current/info_gotchas_operators.html and info_gotchas_meshes.html
- Release notes per version: developer.blender.org/docs/release_notes/<version>/python_api/
- Unreal FBX static mesh pipeline: dev.epicgames.com/documentation/en-us/unreal-engine/fbx-static-mesh-pipeline-in-unreal-engine
- Godot node-type suffixes: docs.godotengine.org, "Importing 3D scenes"

