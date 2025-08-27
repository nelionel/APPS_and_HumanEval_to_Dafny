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
        _SRC = "class Vector:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    \n    def __add__(self, other):\n        return Vector(self.x + other.x, self.y + other.y)\n    \n    def __sub__(self, other):\n        return Vector(self.x - other.x, self.y - other.y)\n    \n    def to(self, other):\n        return other - self\n    \n    def __repr__(self):\n        return \"(%s %s)\" % (self.x, self.y)\n\n    def dot(self, other):\n        return self.x * other.y - self.y * other.x\n    \n    def lensq(self):\n        return self.x ** 2 + self.y ** 2\n\nVec = Vector\n\ndef getH(p, a, b):\n    s2 = p.to(a).dot(p.to(b))\n    # a * h / 2 = s\n    # h = s * 2 / a\n    return s2 / (a.to(b).lensq() ** 0.5)\n\npts = [Vec(*list(map(int, input().split()))) for i in range(int(input()))]\nn = len(pts)\npts.append(pts[0])\npts.append(pts[1])\n\nans = 12351513153155135135\n\nfor i in range(n):\n    ans = min(ans, getH(pts[i + 1], pts[i], pts[i + 2])/2)\n\nprint(ans)\n"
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
