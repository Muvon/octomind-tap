"""Check and repair a mesh, with a before/after report.

Check: uv run --python 3.12 --with 'trimesh[easy]==5.2.5' --with manifold3d==4.0.0 python mesh_repair.py check in.stl
Fix:   same command plus --with fast-simplification==0.2.0 and: fix in.stl out.stl [--faces 50000] [--drop-small 0.01]
Prints JSON. Exit code 1 when the result is not a closed, consistently wound solid with positive volume.
"""
import argparse
import json
import sys

import manifold3d
import numpy as np
import trimesh
from trimesh import repair

SAMPLE_POINTS = 5000


def accepted_by_manifold3d(mesh):
    try:
        manifold = manifold3d.Manifold(
            manifold3d.Mesh(
                vert_properties=np.asarray(mesh.vertices, dtype=np.float32),
                tri_verts=np.asarray(mesh.faces, dtype=np.uint32),
            )
        )
    except manifold3d.ManifoldError:
        return False
    return not manifold.is_empty()


def report(mesh):
    edges, counts = np.unique(mesh.edges_sorted, axis=0, return_counts=True)
    return {
        "faces": len(mesh.faces),
        "bodies": int(mesh.body_count),
        "extents": mesh.extents.round(4).tolist(),
        "watertight": bool(mesh.is_watertight),
        "winding_consistent": bool(mesh.is_winding_consistent),
        "volume": round(float(mesh.volume), 4),
        "open_edges": int((counts == 1).sum()),
        "non_manifold_edges": int((counts > 2).sum()),
        "degenerate_faces": int((~mesh.nondegenerate_faces()).sum()),
        "duplicate_faces": int(len(mesh.faces) - mesh.unique_faces().sum()),
        "accepted_by_manifold3d": accepted_by_manifold3d(mesh),
    }


def passed(r):
    return r["watertight"] and r["winding_consistent"] and r["volume"] > 0 and r["accepted_by_manifold3d"]


def drop_small_bodies(mesh, fraction):
    bodies = mesh.split(only_watertight=False)
    biggest = max(b.area for b in bodies)
    kept = [b for b in bodies if b.area >= fraction * biggest]
    return trimesh.util.concatenate(kept)


def fix(mesh, drop_small):
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.update_faces(mesh.unique_faces())
    mesh.remove_unreferenced_vertices()
    if drop_small:
        mesh = drop_small_bodies(mesh, drop_small)
    repair.fix_winding(mesh)
    repair.fill_holes(mesh)  # closes only small holes; large ones need pymeshlab
    repair.fix_normals(mesh, multibody=True)
    return mesh


def max_deviation(original, simplified):
    samples = simplified.sample(SAMPLE_POINTS)
    _, distance, _ = trimesh.proximity.closest_point(original, samples)
    return float(distance.max())


ap = argparse.ArgumentParser()
ap.add_argument("mode", choices=["check", "fix"])
ap.add_argument("input")
ap.add_argument("output", nargs="?")
ap.add_argument("--faces", type=int, help="decimate to this face count after repair")
ap.add_argument("--drop-small", type=float, default=0.0, help="drop bodies with area below this fraction of the largest")
args = ap.parse_args()

original = trimesh.load(args.input, force="mesh")  # default load merges identical vertices
before = report(original)
if args.mode == "check":
    print(json.dumps({"before": before}, indent=1))
    sys.exit(0 if passed(before) else 1)

if not args.output:
    ap.error("fix needs an output path")
mesh = fix(original.copy(), args.drop_small)
result = {"before": before, "after_repair": report(mesh)}
if args.faces:
    simplified = mesh.simplify_quadric_decimation(face_count=args.faces)
    result["after_decimation"] = report(simplified)
    result["decimation_max_deviation"] = round(max_deviation(mesh, simplified), 4)
    mesh = simplified
mesh.export(args.output)
final = result.get("after_decimation", result["after_repair"])
print(json.dumps(result, indent=1))
sys.exit(0 if passed(final) else 1)
