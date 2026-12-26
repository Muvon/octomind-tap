# /// script
# requires-python = ">=3.10"
# dependencies = ["trimesh==5.2.5", "numpy==2.5.5", "scipy==1.18.1", "rtree==1.4.1", "networkx==3.7", "lxml==6.2.1"]
# ///
"""Printability numbers for one STL or 3MF file: python check_print.py part.3mf [min_wall_mm] [overhang_deg] [--wall-samples N]."""
import argparse
import sys

import numpy as np
import trimesh

DEFAULT_MIN_WALL_MM = 1.2
DEFAULT_OVERHANG_DEG = 45.0
DEFAULT_WALL_SAMPLES = 2000
BED_EPSILON_MM = 1e-3

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("path")
parser.add_argument("min_wall_mm", nargs="?", type=float, default=DEFAULT_MIN_WALL_MM)
parser.add_argument("overhang_deg", nargs="?", type=float, default=DEFAULT_OVERHANG_DEG)
parser.add_argument("--wall-samples", type=int, default=DEFAULT_WALL_SAMPLES, help="surface points sampled for the wall check")
args = parser.parse_args()
path, min_wall_mm, overhang_deg, wall_samples = args.path, args.min_wall_mm, args.overhang_deg, args.wall_samples

mesh = trimesh.load(path, force="mesh")
bodies = mesh.split(only_watertight=False)

print("extents_mm", mesh.extents.round(2).tolist(), "bounds_mm", mesh.bounds.round(2).tolist())
print("watertight", mesh.is_watertight, "winding_consistent", mesh.is_winding_consistent)
print("volume_mm3", round(float(mesh.volume), 1), "bodies", len(bodies), "euler_number", mesh.euler_number)

# Downward-facing area steeper than the limit, ignoring faces that lie on the bed.
down = -mesh.face_normals[:, 2]
on_bed = mesh.triangles[:, :, 2].max(axis=1) < mesh.bounds[0, 2] + BED_EPSILON_MM
steep = (down > np.sin(np.radians(overhang_deg))) & ~on_bed
print("overhang_area_mm2", round(float(mesh.area_faces[steep].sum()), 1), "limit_deg", overhang_deg)

# Wall thickness: from sampled surface points, distance along the inward normal to the opposite surface.
# The minimum is over the sample only: a small thin feature between samples can be missed.
points, face_ids = trimesh.sample.sample_surface(mesh, wall_samples, seed=0)
inward = -mesh.face_normals[face_ids]
origins = points + inward * BED_EPSILON_MM
hits, ray_ids, _ = mesh.ray.intersects_location(origins, inward, multiple_hits=False)
problems = []
if len(hits) == 0:
    thin = 0
    print("wall_sampled_min_mm none: no ray hit the opposite surface, wall check skipped (open or single-sided mesh)")
    problems.append("wall check not possible: no ray hit an opposite surface")
else:
    thickness = np.linalg.norm(hits - origins[ray_ids], axis=1)
    thin = int((thickness < min_wall_mm).sum())
    print("wall_sampled_min_mm", round(float(thickness.min()), 2), "samples_below_limit", thin, "of", len(thickness), "rays_hit_of", wall_samples, "limit_mm", min_wall_mm)

if not mesh.is_watertight:
    problems.append("not watertight")
if len(bodies) > 1:
    problems.append("several bodies: separate parts or a sealed cavity")
if thin:
    problems.append("walls below limit")
print("RESULT", "FAIL: " + "; ".join(problems) if problems else "PASS (wall check is a sample of %d points, not proof)" % wall_samples)
sys.exit(1 if problems else 0)