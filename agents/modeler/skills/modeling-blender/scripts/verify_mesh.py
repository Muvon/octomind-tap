"""Run inside Blender: blender -b scene.blend --python-exit-code 1 --python verify_mesh.py -- --out report.json
Checks every visible mesh object as evaluated (modifiers applied, world space), writes JSON, exits 1 on failure."""
import argparse, json, sys
import bpy, bmesh

NON_UNIT_SCALE_EPS = 1e-6
ZERO_AREA_EPS = 1e-12

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--size", help="expected overall bounding box X,Y,Z in metres")
ap.add_argument("--tol", type=float, default=0.001, help="size tolerance in metres")
ap.add_argument("--open-ok", action="store_true", help="skip the closed-surface check (planes, cloth)")
args = ap.parse_args(argv)

depsgraph = bpy.context.evaluated_depsgraph_get()
report = {"blender": bpy.app.version_string, "objects": [], "failures": []}
lo = [float("inf")] * 3
hi = [float("-inf")] * 3

for obj in bpy.context.scene.objects:
    if obj.type != "MESH" or not obj.visible_get():
        continue
    evaluated = obj.evaluated_get(depsgraph)
    bm = bmesh.new()
    bm.from_mesh(evaluated.to_mesh())
    evaluated.to_mesh_clear()
    bm.transform(obj.matrix_world)
    for v in bm.verts:
        for i in range(3):
            lo[i] = min(lo[i], v.co[i])
            hi[i] = max(hi[i], v.co[i])
    info = {
        "name": obj.name,
        "verts": len(bm.verts),
        "tris": sum(len(f.verts) - 2 for f in bm.faces),
        "open_edges": sum(1 for e in bm.edges if not e.is_manifold),
        "loose_verts": sum(1 for v in bm.verts if not v.link_edges),
        "zero_area_faces": sum(1 for f in bm.faces if f.calc_area() < ZERO_AREA_EPS),
        "volume_m3": bm.calc_volume(signed=True),
        "scale": [round(s, 6) for s in obj.scale],
        "material_slots": len(obj.material_slots),
    }
    bm.free()
    report["objects"].append(info)
    if any(abs(abs(s) - 1) > NON_UNIT_SCALE_EPS for s in obj.scale):
        report["failures"].append(f"{obj.name}: scale {info['scale']} not applied")
    if not args.open_ok and info["open_edges"]:
        report["failures"].append(f"{obj.name}: {info['open_edges']} open or non-manifold edges")
    if not args.open_ok and info["volume_m3"] <= 0:
        report["failures"].append(f"{obj.name}: volume {info['volume_m3']:.6g} m3 (inside-out or empty)")
    if info["loose_verts"] or info["zero_area_faces"]:
        report["failures"].append(f"{obj.name}: loose verts or zero-area faces")

if not report["objects"]:
    report["failures"].append("no visible mesh objects")
else:
    report["bbox_m"] = [round(h - l, 6) for l, h in zip(lo, hi)]
    if args.size:
        want = [float(x) for x in args.size.split(",")]
        if any(abs(a - b) > args.tol for a, b in zip(report["bbox_m"], want)):
            report["failures"].append(f"bbox {report['bbox_m']} != expected {want}")

report["ok"] = not report["failures"]
with open(args.out, "w") as fh:
    json.dump(report, fh, indent=2)
print(json.dumps(report))
sys.exit(0 if report["ok"] else 1)

