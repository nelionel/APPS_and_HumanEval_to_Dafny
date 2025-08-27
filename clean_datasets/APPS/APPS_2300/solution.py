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
        _SRC = "from sys import *\nfrom math import *\n\nmod = 1000000000\nf = [0 for i in range(200)]\nf[0] = f[1] = 1\nfor i in range(2, 200):\n  f[i] = f[i - 1] + f[i - 2]\nn, m = stdin.readline().split()\nn = int(n)\nm = int(m)\na = list(map(int, stdin.readline().split()))\nfor i in range(m):\n  tp, x, y = stdin.readline().split()\n  tp = int(tp)\n  x = int(x)\n  y = int(y)\n  if tp == 1:\n    x -= 1\n    a[x] = y\n  else:\n    s = 0\n    x -= 1\n    y -= 1\n    for p in range(y - x + 1):\n      s += f[p] * a[x + p]\n    print(s % mod)\n"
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
