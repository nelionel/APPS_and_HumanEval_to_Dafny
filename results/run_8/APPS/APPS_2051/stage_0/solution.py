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
        _SRC = "from collections import defaultdict\n\nn, m, k = [int(x) for x in input().split()]\nc = [0] + [int(x) for x in input().split()]\ng = defaultdict(lambda: [])\nfor i in range(m):\n    l, r = [int(x) for x in input().split()]\n    g[l].append(r)\n    g[r].append(l)\ndone = [0] * (1 + n)\nans = 0\nfor i in range(n):\n    i += 1\n    if done[i]:\n        continue\n    q = [i]\n    p = 0\n    mn = set([i])\n    mcx = defaultdict(lambda: 0)\n    while p != len(q):\n        t = q[p]\n        p += 1\n        if done[t]:\n            continue\n        done[t] = 1\n        mcx[c[t]] += 1\n        mn.add(t)\n        for ne in g[t]:\n            q.append(ne)\n    fcol = None\n    maxn = -1\n    for col, num in list(mcx.items()):\n        if num >= maxn:\n            maxn = num\n            fcol = col\n    if fcol:\n        for ob in mn:\n            if c[ob] != fcol and len(g[ob]) > 0:\n                c[ob] = fcol\n                ans += 1\nprint(ans)\n"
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
