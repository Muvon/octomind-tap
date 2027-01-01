"""Run inside Blender: blender -b scene.blend --python-exit-code 1 --python render_views.py -- --out renders/ [--size 768]
Writes front, side, top and three-quarter PNGs of all visible meshes (Workbench engine, no lights needed)."""
import argparse, math, os, sys
import bpy
from mathutils import Vector

VIEWS = {  # name: direction from the model centre to the camera (Z up)
    "front": (0, -1, 0),
    "side": (1, 0, 0),
    "top": (0, 0, 1),
    "three_quarter": (1, -1, 0.8),
}
FIT_MARGIN = 1.15
CLIP_START_RATIO = 0.01  # of camera distance; the default 0.1 m clips parts under ~70 mm
CLIP_END_RATIO = 10

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--size", type=int, default=768)
args = ap.parse_args(argv)
os.makedirs(args.out, exist_ok=True)

scene = bpy.context.scene
corners = [obj.matrix_world @ Vector(c) for obj in scene.objects
           if obj.type == "MESH" and obj.visible_get() for c in obj.bound_box]
if not corners:
    sys.exit("no visible mesh objects")
lo = Vector(min(c[i] for c in corners) for i in range(3))
hi = Vector(max(c[i] for c in corners) for i in range(3))
centre = (lo + hi) / 2
radius = max((hi - lo).length / 2, 1e-6)

cam_data = bpy.data.cameras.new("verify_cam")
cam_data.angle = math.radians(35)
cam = bpy.data.objects.new("verify_cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.resolution_x = scene.render.resolution_y = args.size
scene.render.image_settings.file_format = "PNG"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "OBJECT"
distance = radius / math.sin(cam_data.angle / 2) * FIT_MARGIN
cam_data.clip_start = distance * CLIP_START_RATIO
cam_data.clip_end = distance * CLIP_END_RATIO

for name, direction in VIEWS.items():
    d = Vector(direction).normalized()
    cam.location = centre + d * distance
    cam.rotation_euler = (centre - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(args.out, f"{name}.png")
    bpy.ops.render.render(write_still=True)
    print("wrote", scene.render.filepath)

bpy.data.objects.remove(cam)
bpy.data.cameras.remove(cam_data)
