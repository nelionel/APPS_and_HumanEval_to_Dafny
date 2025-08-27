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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\ng = [list() for _ in range(n)]\nfor _ in range(n-1):\n  u,v = list(map(int, input().split()))\n  g[u-1].append(v-1)\n  g[v-1].append(u-1)\nst = [x*2-1 for x in a] + [0]\np = [-1]*n\nq = [0]\nwhile q:\n  v = q.pop()\n  for x in g[v]:\n    if x == p[v]: continue\n    p[x] = v\n    q.append(x)\n      \nseen = [0]*n\nq = [0]\nwhile q:\n  v = q[-1]\n  if seen[v]:\n    q.pop()\n    if st[v] > 0:\n      st[p[v]] += st[v]\n  else:\n    for x in g[v]:\n      if x == p[v]: continue\n      q.append(x)\n    seen[v] = 1\n\nseen = [0]*n\nq = [0]\nwhile q:\n  v = q.pop()\n  for x in g[v]:\n    if x == p[v]: continue\n    c = st[v]\n    if st[x] > 0: c -= st[x]\n    if c > 0: st[x] += c\n    q.append(x)\n\nprint(*st[:n])\n"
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
