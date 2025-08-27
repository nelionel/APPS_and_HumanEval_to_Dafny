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
        _SRC = "from heapq import *\nn, m = map(int, input().split())\ng = {}\nfor _ in range(m):\n    u, v = map(int, input().split())\n    g.setdefault(u, set()).add(v)\n    g.setdefault(v, set()).add(u)\n\nd = []\nV = set()\nh = [1]\nwhile h:\n    v = heappop(h)\n    if v in V:\n        continue\n    V.add(v)\n    d.append(v)\n    for u in g[v]:\n        heappush(h, u)\nprint(*d)"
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
