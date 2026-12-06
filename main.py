import math, os
s = {(round(20 + 5 * t / 6.28 * math.cos(t)), round(10 + 2.5 * t / 6.28 * math.sin(t))) for t in [i / 20 for i in range(503)]}
art = '\n'.join(''.join('*' if (x, y) in s else ' ' for x in range(41)) for y in range(21))
print(art)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(art)
assert all(len(row) == 41 for row in art.split("\n")) and len(art.split("\n")) == 21
