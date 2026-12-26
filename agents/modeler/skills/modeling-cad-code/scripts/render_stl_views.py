"""Render four fixed views of an STL to one PNG, no display needed.
Usage: python render_stl_views.py part.stl views.png"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

VIEWS = ((25, 35), (25, -145), (90, -90), (0, -90))  # (elevation, azimuth): iso, back iso, top, front
LIGHT = np.array([0.4, -0.5, 0.75]) / np.linalg.norm([0.4, -0.5, 0.75])

mesh = trimesh.load(sys.argv[1], force="mesh")
triangles = mesh.vertices[mesh.faces]
shade = 0.35 + 0.65 * np.clip(mesh.face_normals @ LIGHT, 0, 1)
colors = np.stack([0.45 * shade, 0.62 * shade, 0.8 * shade, np.ones_like(shade)], axis=1)
low, high = mesh.bounds
center, radius = (low + high) / 2, (high - low).max() / 2

fig = plt.figure(figsize=(14, 3.6), dpi=100)
for i, (elev, azim) in enumerate(VIEWS):
    ax = fig.add_subplot(1, len(VIEWS), i + 1, projection="3d")
    ax.add_collection3d(Poly3DCollection(triangles, facecolors=colors, edgecolors=colors, linewidths=0.3))
    ax.set_xlim(center[0] - radius, center[0] + radius)
    ax.set_ylim(center[1] - radius, center[1] + radius)
    ax.set_zlim(center[2] - radius, center[2] + radius)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev, azim)
    ax.set_axis_off()
fig.savefig(sys.argv[2], bbox_inches="tight")
