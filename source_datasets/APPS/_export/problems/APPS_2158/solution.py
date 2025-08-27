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
        _SRC = "import sys\n\nsys.setrecursionlimit(10**6)\n\nans = 0\n\ndef solve():\n    n = int(input())\n    Adj = [[] for i in range(n)]\n\n    for i in range(n - 1):\n        ai, bi, ci = map(int, sys.stdin.readline().split())\n        Adj[ai].append((bi, ci))\n        Adj[bi].append((ai, ci))\n\n    dfs(n, Adj, -1, 0, 0)\n\n    print(ans)\n\ndef dfs(n, Adj, p, u, cost):\n    if u != 0 and len(Adj[u]) == 1:\n        nonlocal ans\n        ans = max(ans, cost)\n        return\n\n    for (v, c) in Adj[u]:\n        if p == v:\n            continue\n        dfs(n, Adj, u, v, cost + c)\n\ndef __starting_point():\n    solve()\n__starting_point()"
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
