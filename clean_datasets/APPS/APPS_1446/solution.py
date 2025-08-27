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
        _SRC = "#!/usr/bin/env python3\nfrom sys import stdin\nfrom bisect import bisect_left, bisect_right\n    \nINF = int(1e9)\n\ndef find(par, a):\n    if par[a] == a:\n        return a\n    par[a] = find(par, par[a])\n    return par[a]\n\ndef union(par, rnk, a, b):\n    a = find(par,a)\n    b = find(par,b)\n    if a==b:\n        return\n    \n    if rnk[a]<rnk[b]:\n        par[a] = b\n    else:\n        par[b] = a\n        if rnk[a]==rnk[b]:\n            rnk[a] += 1\n    \ndef solve():\n    n, m, k = map(int, stdin.readline().split())\n    cnts = list(map(int, stdin.readline().split()))\n    for i in range(1,k):\n        cnts[i] += cnts[i-1]\n    \n    group = list(range(n))\n    rnk = [0 for i in range(n)]\n    adj = [[INF for j in range(k)] for i in range(k)]\n    for i in range(m):\n        u, v, x = map(int, stdin.readline().split())\n        if x==0:\n            union(group, rnk, u-1, v-1)\n        tu = bisect_left(cnts, u)\n        tv = bisect_left(cnts, v)\n        adj[tu][tv] = min(adj[tu][tv], x)\n        adj[tv][tu] = min(adj[tv][tu], x)\n    \n    p = 0\n    for i in range(k):\n        cur = group[p]\n        while p<cnts[i]:\n            if group[p]!=cur:\n                print(\"No\")\n                return\n            p += 1\n    print(\"Yes\")\n    \n    for p in range(k):\n        for i in range(k):\n            for j in range(k):\n                adj[i][j] = min(adj[i][j], adj[i][p]+adj[p][j])\n    \n    for i in range(k):\n        adj[i][i] = 0\n        for j in range(k):\n            if adj[i][j] == INF:\n                adj[i][j] = -1\n    \n    for i in range(k):\n        print(' '.join(map(lambda x: str(x), adj[i])))\n    \n    \nsolve()"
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
