"""Turn an image into a watertight lithophane STL: dark pixels print thick, bright pixels thin.

Run: uv run --python 3.12 --with numpy==2.5.5 --with pillow==13.0.0 --with trimesh==5.2.5 \
  python heightmap_to_stl.py photo.jpg out.stl --width-mm 100
Image reads correctly when viewed from +Z (relief side). Use --mirror to view from the flat side.
"""
import argparse
import numpy as np
import trimesh
from PIL import Image, ImageOps

ap = argparse.ArgumentParser()
ap.add_argument("image")
ap.add_argument("out")
ap.add_argument("--width-mm", type=float, required=True, help="picture width, border not included")
ap.add_argument("--min-mm", type=float, default=0.8, help="thickness of the brightest pixel")
ap.add_argument("--max-mm", type=float, default=3.0, help="thickness of the darkest pixel and the border")
ap.add_argument("--pitch-mm", type=float, default=0.25, help="grid spacing; finer only grows the file")
ap.add_argument("--border-mm", type=float, default=2.0)
ap.add_argument("--mirror", action="store_true")
args = ap.parse_args()

img = ImageOps.exif_transpose(Image.open(args.image)).convert("L")
cols = round(args.width_mm / args.pitch_mm) + 1  # grid points, so the span is exactly the width
rows = round(cols * img.height / img.width)
luma = np.asarray(img.resize((cols, rows), Image.LANCZOS), dtype=np.float64) / 255.0
if args.mirror:
    luma = luma[:, ::-1]
pad = round(args.border_mm / args.pitch_mm)
luma = np.pad(luma, pad, constant_values=0.0)  # 0 = darkest = full thickness
thickness = args.max_mm - luma * (args.max_mm - args.min_mm)
h, w = thickness.shape

ys, xs = np.mgrid[0:h, 0:w]
xy = np.column_stack([xs.ravel() * args.pitch_mm, (h - 1 - ys.ravel()) * args.pitch_mm])
top = np.column_stack([xy, thickness.ravel()])
bottom = np.column_stack([xy, np.zeros(h * w)])
vertices = np.vstack([top, bottom])
n = h * w
idx = np.arange(n).reshape(h, w)

a, b, c, d = idx[:-1, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel(), idx[1:, :-1].ravel()
quad_top = np.vstack([np.column_stack([a, d, c]), np.column_stack([a, c, b])])  # normal +Z
quad_bottom = quad_top[:, ::-1] + n  # normal -Z

ring = np.concatenate([idx[0, :-1], idx[:-1, -1], idx[-1, :0:-1], idx[:0:-1, 0]])  # boundary, one lap
nxt = np.roll(ring, -1)
walls = np.vstack([np.column_stack([ring, nxt + n, ring + n]), np.column_stack([ring, nxt, nxt + n])])

mesh = trimesh.Trimesh(vertices, np.vstack([quad_top, quad_bottom, walls]), process=True)
if mesh.volume < 0:
    mesh.invert()
assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0, "lithophane mesh is not a closed solid"
mesh.export(args.out)
print(f"{args.out}: {len(mesh.faces)} faces, extents {mesh.extents.round(2).tolist()} mm, volume {mesh.volume:.0f} mm3")
