"""Convert a GLB to USDZ with Blender's Python module.

Usage: glb_to_usdz.py in.glb out.usdz [max_texture_size]
max_texture_size is one of 256, 512, 1024, 2048, 4096; default 2048.
"""

import argparse
import sys

import bpy

SIZES = ("256", "512", "1024", "2048", "4096")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("src")
    parser.add_argument("dst")
    parser.add_argument("max_texture_size", nargs="?", default="2048", choices=SIZES)
    args = parser.parse_args()
    if not args.dst.endswith(".usdz"):
        parser.error("output must end in .usdz")

    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=args.src)
    bpy.ops.wm.usd_export(filepath=args.dst, usdz_downscale_size=args.max_texture_size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
