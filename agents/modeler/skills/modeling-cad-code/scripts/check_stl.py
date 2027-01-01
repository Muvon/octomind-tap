"""Check an exported STL against numbers derived from the design parameters.
Usage: python check_stl.py part.stl --volume 46840 --bbox 60 40 20
Exit 1 when any check fails, so a script or CI step stops on bad geometry."""
import argparse
import json
import sys

import trimesh

parser = argparse.ArgumentParser()
parser.add_argument("stl")
parser.add_argument("--volume", type=float, required=True, help="expected volume, mm^3")
parser.add_argument("--bbox", type=float, nargs=3, required=True, metavar=("X", "Y", "Z"))
parser.add_argument("--volume-tol", type=float, default=0.01, help="relative tolerance")
parser.add_argument("--bbox-tol", type=float, default=0.05, help="mm")
args = parser.parse_args()

mesh = trimesh.load(args.stl, force="mesh")
bodies = len(mesh.split(only_watertight=False))
checks = {
    "watertight": bool(mesh.is_watertight),
    "winding_consistent": bool(mesh.is_winding_consistent),
    "single_body": bodies == 1,
    # signed volume: flipped normals give a negative number and fail here
    "volume_matches": bool(abs(mesh.volume - args.volume) <= args.volume_tol * args.volume),
    "bbox_matches": bool(all(abs(got - want) <= args.bbox_tol for got, want in zip(mesh.extents, args.bbox))),
}
report = {
    "checks": checks,
    "volume_mm3": round(float(mesh.volume), 3),
    "extents_mm": [round(float(v), 3) for v in mesh.extents],
    "bodies": bodies,
    "triangles": len(mesh.faces),
}
print(json.dumps(report, indent=2))
sys.exit(0 if all(checks.values()) else 1)
