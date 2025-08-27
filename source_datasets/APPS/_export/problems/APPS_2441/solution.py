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
        _SRC = "__author__ = 'Gleb'\n\nfrom time import time\nfrom collections import defaultdict\nfrom bisect import bisect_left, bisect_right\n\nn, m = int(input()) + 1, 1000000007\nq, p = [[] for i in range(n)], [[] for i in range(n)]\nw = [0] + list(map(int, input().split()))\nfor i in range(int(input())):\n    u, v = map(int, input().split())\n    p[u].append(v)\n    q[v].append(u)\nr = set(i for i in range(1, n) if not p[i] or not q[i])\ns, t = 0, 1\nwhile r:\n    i = r.pop()\n    s += w[i]\n    for j in p[i]:\n        q[j].remove(i)\n        if not q[j]: r.add(j)\n    for j in q[i]:\n        p[j].remove(i)\n        if not p[j]: r.add(j)\nr = set(i for i in range(1, n) if p[i] and q[i])\nwhile r:\n    i = r.pop()\n    h = p[i]\n    d, k = w[i], 1\n    while h:\n        i = h.pop()\n        if not i in r: continue\n        r.remove(i)\n        h += p[i]\n        if w[i] == d: k += 1\n        elif w[i] < d: d, k = w[i], 1\n    s += d\n    t = (t * k) % m\nprint(s, t)"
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
