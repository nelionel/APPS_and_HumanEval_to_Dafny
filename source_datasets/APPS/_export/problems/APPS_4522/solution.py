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
        _SRC = "n, m = list(map(int, input().split()))\nmaxN = 2 * (10 ** 5) + 10\nedges = [[] for i in range(0, maxN)]\nque = [[] for _ in range(0, maxN)]\nans = [0] * m\nsz = [1 for _ in range(0, n)]\np = [i for i in range(0, n)]\ntotal_sum = 0\n\ndef get(u):\n    if p[u] == u:\n        return u\n    p[u] = get(p[u])\n    return p[u]\n\n\ndef unite(u, v):\n    u = get(u)\n    v = get(v)\n    if u == v:\n        return\n    nonlocal total_sum\n    total_sum -= (sz[u] * (sz[u] - 1)) // 2\n    total_sum -= (sz[v] * (sz[v] - 1)) // 2\n    total_sum += ((sz[u] + sz[v]) * (sz[u] + sz[v] - 1)) // 2\n    if sz[u] < sz[v]:\n        p[u] = v\n        sz[v] += sz[u]\n    else:\n        p[v] = u\n        sz[u] += sz[v]\n\n\nfor i in range(1, n):\n    u, v, w = list(map(int, input().split()))\n    u -= 1\n    v -= 1\n    edges[w].append((u, v))\nques = list(map(int, input().split()))\n\nfor i in range(0, m):\n    que[ques[i]].append(i)\nfor i in range(0, maxN):\n    for u, v in edges[i]:\n        unite(u, v)\n    for id in que[i]:\n        ans[id] = total_sum\nprint(\" \".join(str(x) for x in ans))\n\n\n\n\n\n"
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
