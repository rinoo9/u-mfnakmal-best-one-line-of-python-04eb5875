import math, os
s = {(round(20 + 5 * t / 6.28 * math.cos(t)), round(10 + 2.5 * t / 6.28 * math.sin(t))) for t in [i / 20 for i in range(503)]}
art = '\n'.join(''.join('*' if (x, y) in s else ' ' for x in range(41)) for y in range(21))
print(art)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(art)
assert all(len(row) == 41 for row in art.split("\n")) and len(art.split("\n")) == 21

# the curve winds outward as the angle grows, so each loop lands a little further from the middle
# radius grows in step with the angle, which keeps the arms of the spiral evenly spaced
# five hundred and three sample points trace the whole path across a grid forty-one wide and twenty-one tall

# the picture is assembled row by row, top to bottom, with a star wherever the curve passes through
# plain standard library only, so the same file runs anywhere python itself runs
