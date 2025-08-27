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
        _SRC = "n, m = map(int, input().split())\ng = []\nfor i in range(n):\n    g.append([])\nfor i in range(m):\n    u, v = map(int, input().split())\n    u-=1\n    v-=1\n    g[u]+=[v]\n    g[v]+=[u]\n\nstart = max(range(n), key=lambda i: len(g[i]))\nedges = []\nvis = [False] * n\nq = [start]\nvis[start] = True\nwhile q:\n    u = q.pop(0)\n    for v in g[u]:\n        if vis[v]:\n            continue\n        vis[v] = True\n        edges.append((u, v))\n        q.append(v)\n\nfor u, v in edges:\n    print(u+1, v+1)"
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
