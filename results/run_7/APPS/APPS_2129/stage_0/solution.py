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
        _SRC = "import sys\nimport collections\nrlines = sys.stdin.readlines()\nlines = (l.strip() for l in rlines)\n\ndef eucycle(n,m,adj):\n    diredges = []\n    us = list(adj.keys())\n    for u in us:\n        while adj[u]:\n            v0 = u\n            v1 = adj[v0].pop()\n            adj[v1].remove(v0)\n            diredges.append((v0,v1))\n            while v1 != u:\n                v0 = v1\n                v1 = adj[v0].pop()\n                adj[v1].remove(v0)\n                diredges.append((v0,v1))\n    return diredges\n\ndef solve(n,m,edges):\n    adj = collections.defaultdict(set)\n    diredges = []\n    for u,v in edges:\n        adj[u].add(v)\n        adj[v].add(u)\n    odds = set(u for u in adj if len(adj[u])%2 == 1)\n    ans = n - len(odds)\n    assert(len(odds)%2 == 0)\n    for o in odds:\n        adj[n+1].add(o)\n        adj[o].add(n+1)\n    diredges = eucycle(n+1,m,adj)\n    return str(ans) + '\\n' + '\\n'.join(str(u) + ' ' + str(v) for (u,v) in diredges\\\n            if u != n+1 and v != n+1)\n\n\nt = int(next(lines))\n\nfor ti in range(t):\n    n,m = [int(s) for s in next(lines).split()]\n    edges = []\n    for ei in range(m):\n        u,v = [int(s) for s in next(lines).split()]\n        edges.append((u,v))\n    #print(edges)\n    print(solve(n,m,edges))\n\n"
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
