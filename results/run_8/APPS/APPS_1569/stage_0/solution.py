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
        _SRC = "f = lambda: map(int, input().split())\ng = lambda: (a.i, b.i) if a.i < b.i else (b.i, a.i)\n\nclass T:\n    def __init__(t, i):\n        t.i = i\n        t.s = t.v = t.u = 0\n        t.p = []\n\nn, m = f()\nt = [T(i) for i in range(n + 1)]\nd, l = [], []\nfor k in range(m):\n    i, j, q = f()\n    a, b = t[i], t[j]\n    a.p.append(b)\n    b.p.append(a)\n    if q: d += [g()]\nd = set(d)\nx, y = [], []\na = t[1]\na.u = 1\nwhile a.i < n:\n    for b in a.p:\n        v = a.v + (g() in d)\n        if not b.u or b.u > a.u and v > b.v: b.v, b.s = v, a.i\n        if not b.u:\n            b.u = a.u + 1\n            y.append(b.i)\n    if not x:\n        x, y = y, x\n        x.reverse()\n    a = t[x.pop()]\nwhile a.i > 1:\n    b = t[a.s]\n    a.p.remove(b)\n    b.p.remove(a)\n    if g() in d: d.remove(g())\n    else: l += [(a.i, b.i)]\n    a = b\nprint(len(l) + len(d))\nfor a, b in l: print(a, b, 1)\nfor a, b in d: print(a, b, 0)"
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
