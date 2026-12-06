import os

# A heart drawn by a single inequality: a point (x, y) sits inside the
# classic heart curve exactly when (x**2 + y**2 - 1)**3 - x**2 * y**3 <= 0.
# One nested comprehension below evaluates that test on a 41x21 grid.
W, H = 41, 21

art = "\n".join(
    "".join(
        "*" if ((c * 3 / (W - 1) - 1.5) ** 2 + (1.2 - r * 2.15 / (H - 1)) ** 2 - 1) ** 3
        - (c * 3 / (W - 1) - 1.5) ** 2 * (1.2 - r * 2.15 / (H - 1)) ** 3 <= 0
        else " "
        for c in range(W)
    )
    for r in range(H)
)

assert art.count("*") == 457, "heart star count changed"
print(art)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as handle:
    handle.write(art)
