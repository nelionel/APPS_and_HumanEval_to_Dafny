import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "import math\ndef dist(x, y, x1, y1, x2, y2):\n    a = x-x1\n    b = y-y1\n    c = x2-x1\n    d = y2-y1\n    dot = a*c+b*d\n    lensq = c*c+d*d\n    param=-1\n    if lensq != 0:\n        param = dot / lensq\n    if param < 0:\n        xx = x1\n        yy = y1\n    elif param > 1:\n        xx = x2\n        yy = y2\n    else:\n        xx = x1 + param * c\n        yy = y1 + param * d\n\n    dx = x - xx\n    dy = y - yy\n    return (dx*dx+dy*dy)**0.5\ndef dist2(x, y):\n    return ((x[0]-y[0])**2+(x[1]-y[1])**2)**0.5\nimport math\nmaxx = -1\nminn = 100000000000000000\npts = []\na, b, c = list(map(int, input().split(' ')))\nfor i in range(a):\n    x, y = list(map(int, input().split(' ')))\n    pts.append([x, y])\n\nk = []\nfor i in pts:\n    k.append(dist2(i, [b, c]))\npts.append(pts[0])\nfor i in range(a):\n    k.append(dist(b, c, pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1]))\n\nprint((max(k)**2-min(k)**2)*math.pi)\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
