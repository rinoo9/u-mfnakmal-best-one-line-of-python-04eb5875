import math
import os

# An Archimedean spiral: the angle grows steadily and the radius grows
# with it, so the points wind outward from the centre of the grid.
TWO_PI = 6.28
GRID_WIDTH = 41
GRID_HEIGHT = 21
STEP_COUNT = 503


def spiral_points():
    points = set()
    for step in range(STEP_COUNT):
        angle = step / 20
        radius_x = 5 * angle / TWO_PI
        radius_y = 2.5 * angle / TWO_PI
        x = round(20 + radius_x * math.cos(angle))
        y = round(10 + radius_y * math.sin(angle))
        points.add((x, y))
    return points


def draw(points):
    rows = []
    for y in range(GRID_HEIGHT):
        row = "".join("*" if (x, y) in points else " " for x in range(GRID_WIDTH))
        rows.append(row)
    return "\n".join(rows)


art = draw(spiral_points())
assert art.count("*") == 219, "spiral star count changed"
print(art)
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w") as handle:
    handle.write(art)
