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
        _SRC = "n = int(input())\n\nA = list(map(int, input().split()))\n\nmaxDist = [0] * n\n\nG = [[] for _ in range(n)]\n\nfor v in range(1, n):\n    u, d = tuple(map(int, input().split()))\n    u -= 1\n    G[v].append((u, d))\n    G[u].append((v, d))\n\n\nseen = [False] * n\nseen[0] = True\nq = [0]\nto_remove = []\n\nwhile q:\n    v = q.pop();\n    for u, dist in G[v]:\n        if not seen[u]:\n            seen[u] = True\n            maxDist[u] = max(dist, maxDist[v] + dist)\n            if maxDist[u] > A[u]:\n                to_remove.append(u)\n            else:\n                q.append(u)\n\ncount = 0\nwhile to_remove:\n    v = to_remove.pop()\n    count += 1\n    for u, _ in G[v]:\n        if not seen[u]:\n            seen[u] = True\n            to_remove.append(u)\n\nprint(count)"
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
