#!/usr/bin/env python3
"""Best One Line of Python -- make.fun entry. Writes one line of Python (at most 500 characters) to /output/entry.txt. Pure standard library, deterministic: the same bytes on every run."""
import os
LINE = """import math;s={(round(20+5*t/6.28*math.cos(t)),round(10+2.5*t/6.28*math.sin(t)))for t in[i/20 for i in range(503)]};print('\\n'.join(''.join('*'if(x,y)in s else' 'for x in range(41))for y in range(21)))"""
def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), path))
if __name__ == "__main__":
    main()
