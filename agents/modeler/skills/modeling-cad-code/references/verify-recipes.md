# Verification recipes for CAD scripts

Example part scripts for build123d, CadQuery and OpenSCAD. The mesh check `check_stl.py` and the render script `render_stl_views.py` are listed under Skill Resources. The build123d commands were run on macOS; the first run of the render script builds a matplotlib font cache and is slow.

## part.py: build123d script with parameters, asserts and exports

Run: `uv run --python 3.12 --with build123d==0.15.0 python part.py`

```python
import math
from pathlib import Path
from build123d import *

OUT = Path(__file__).parent

# Parameters, millimetres. Nothing below this block contains a bare dimension.
length, width, height = 60.0, 40.0, 20.0
corner_r = 3.0
hole_d = 4.0
hole_pitch_x, hole_pitch_y = 40.0, 20.0
hole_count = 4
assert corner_r < min(length, width) / 2 and hole_d < min(hole_pitch_x, hole_pitch_y)

with BuildPart() as bp:
    Box(length, width, height)
    top = bp.faces().sort_by(Axis.Z)[-1]  # sorted, never an index into an unsorted list
    with BuildSketch(top):
        with GridLocations(hole_pitch_x, hole_pitch_y, 2, 2):
            Circle(hole_d / 2)
    extrude(amount=-height, mode=Mode.SUBTRACT)  # negative amount cuts into the part
    fillet(bp.edges().filter_by(Axis.Z), corner_r)  # last, after every cut

part = bp.part

# Expected numbers come from the parameters, not from the model.
expected_volume = (
    length * width * height
    - hole_count * math.pi * (hole_d / 2) ** 2 * height
    - 4 * corner_r**2 * (1 - math.pi / 4) * height
)
size = part.bounding_box().size
assert part.is_valid
assert len(part.solids()) == 1
assert abs(part.volume - expected_volume) < 0.005 * expected_volume
assert abs(size.X - length) < 0.01 and abs(size.Y - width) < 0.01 and abs(size.Z - height) < 0.01
through_holes = [f for f in part.faces().filter_by(GeomType.CYLINDER) if abs(f.radius - hole_d / 2) < 1e-6]
assert len(through_holes) == hole_count, len(through_holes)

export_step(part, OUT / "part.step")
export_stl(part, OUT / "part.stl", tolerance=0.01, angular_tolerance=0.1)
print(f"expected_volume={expected_volume:.2f} bbox={length} {width} {height}")```

## CadQuery equivalents (2.8.0)

Run with `--with cadquery==2.8.0`.

```python
import cadquery as cq
from cadquery import exporters

r = (cq.Workplane("XY").box(60, 40, 20)
     .faces(">Z").workplane().rect(40, 20, forConstruction=True).vertices().hole(4)
     .edges("|Z").fillet(3))
assert r.val().isValid() and r.solids().size() == 1
exporters.export(r, "part.step")
exporters.export(r, "part.stl", tolerance=0.01, angularTolerance=0.1)
exporters.export(r, "part.3mf", tolerance=0.01, angularTolerance=0.1)
```

## OpenSCAD equivalent

The OpenSCAD commands below come from the OpenSCAD manual and were not run here, because no OpenSCAD binary was available. Run them once before relying on them.

```openscad
// millimetres
length = 60; width = 40; height = 20;
hole_d = 4;
eps = 0.01;   // cutters extend past the faces they cut
$fn = 64;
assert(hole_d < 20, "hole larger than the hole pitch");
difference() {
  cube([length, width, height], center = true);
  for (x = [-20, 20], y = [-10, 10])
    translate([x, y, 0]) cylinder(d = hole_d, h = height + 2 * eps, center = true);
}
```

`openscad -o part.stl part.scad` then run `check_stl.py`, listed under Skill Resources, on part.stl.
