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
        _SRC = "n = int(input())\nx = []\nfor i in range(n):\n  c, p = map(int, input().split())\n  x += [(p, c, i)]\nk = int(input())\nr = list(map(int, input().split()))\ns = 0\nq = []\nfor (v, c, a) in reversed(sorted(x)):\n  p = -1\n  u = 100000\n  for  (j, z) in enumerate(r):\n    if c <= z < u:\n      p = j\n      u = z\n  if p > -1:\n    r[p] = 0\n    q += [(a, p)]\n    s += v\nprint(len(q), s)\nfor (i, j) in q:\n  print(i + 1, j + 1)"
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
