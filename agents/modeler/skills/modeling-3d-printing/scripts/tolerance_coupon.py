# /// script
# requires-python = "==3.12.*"
# dependencies = ["build123d==0.15.0"]
# ///
"""Clearance coupon: one plate with holes at several clearances plus a pin. Writes STL files to the current directory."""
from build123d import Align, Box, Cylinder, Pos, export_stl

PIN_DIAMETER_MM = 6.0
CLEARANCES_PER_SIDE_MM = [0.1, 0.2, 0.3, 0.4, 0.5]
PLATE_THICKNESS_MM = 4.0
PIN_LENGTH_MM = 10.0
MARGIN_MM = 2.0
WEB_MM = 4.0

pitch = PIN_DIAMETER_MM + 2 * max(CLEARANCES_PER_SIDE_MM) + WEB_MM
plate = Box(
    pitch * len(CLEARANCES_PER_SIDE_MM) + 2 * MARGIN_MM,
    pitch,
    PLATE_THICKNESS_MM,
    align=(Align.MIN, Align.CENTER, Align.MIN),
)
for i, gap in enumerate(CLEARANCES_PER_SIDE_MM):
    hole = Cylinder((PIN_DIAMETER_MM + 2 * gap) / 2, PLATE_THICKNESS_MM)
    plate -= Pos(MARGIN_MM + pitch * (i + 0.5), 0, PLATE_THICKNESS_MM / 2) * hole
pin = Cylinder(PIN_DIAMETER_MM / 2, PIN_LENGTH_MM, align=(Align.CENTER, Align.CENTER, Align.MIN))

assert plate.is_valid and pin.is_valid
export_stl(plate, "coupon_plate.stl")
export_stl(pin, "coupon_pin.stl")
print("wrote coupon_plate.stl coupon_pin.stl; holes per side", CLEARANCES_PER_SIDE_MM)
