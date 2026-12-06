[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rinoo9/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rinoo9/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the [make.fun bounty "Best One Line of Python"](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875): one line of Python that draws a spiral.

## The line

```python
import math;s={(round(20+5*t/6.28*math.cos(t)),round(10+2.5*t/6.28*math.sin(t)))for t in[i/20 for i in range(503)]};print('\n'.join(''.join('*'if(x,y)in s else' 'for x in range(41))for y in range(21)))
```

Runs with plain `python3 main.py` — stdlib only, no dependencies.

The picture comes from one set of points winding outward again and again until the arms fill the frame.
Running main.py prints the spiral and saves the same text as entry.txt.
