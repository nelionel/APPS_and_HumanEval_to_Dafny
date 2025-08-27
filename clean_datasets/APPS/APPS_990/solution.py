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
        _SRC = "from collections import defaultdict\n\n\ndef dfs(s, t):\n    visited = 0\n    q = [(s, 0)]\n    while q:\n        v, used = q.pop()\n        if v == t:\n            return used\n        visited |= used\n        for lb, u in graph[v]:\n            if lb & visited:\n                continue\n            q.append((u, used | lb))\n\n\nn = int(input())\ngraph = [[] for _ in range(n + 1)]\nfor i in range(n - 1):\n    a, b = list(map(int, input().split()))\n    lb = 1 << i\n    graph[a].append((lb, b))\n    graph[b].append((lb, a))\n\nconditions = []\nm = int(input())\nfor i in range(m):\n    u, v = list(map(int, input().split()))\n    conditions.append(dfs(u, v))\n\nlink_conditions = [int(''.join(b), 2) for b in zip(*list(map(('{:0' + str(n - 1) + 'b}').format, conditions)))]\n\ndp = defaultdict(int)\ndp[0] = 1\nfor lc in link_conditions:\n    for fulfilled, pattern in list(dp.items()):\n        dp[fulfilled | lc] += pattern\nprint((dp[(1 << m) - 1]))\n"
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
