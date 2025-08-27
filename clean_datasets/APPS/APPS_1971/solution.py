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
        _SRC = "import math\nimport sys\ninput = sys.stdin.readline\n\nn = int(input())\na = [int(_) - 1 for _ in input().split()]\nvis = [False] * n\ncycles = [[] for _ in range(n + 1)]\nfor i in range(n):\n    if vis[i]: continue\n    cur = i\n    cycle = []\n    while not vis[cur]:\n        vis[cur] = True\n        cycle.append(cur)\n        cur = a[cur]\n    cycles[len(cycle)].append(cycle)\np = [0] * n\nfor i in range(n + 1):\n    if i % 2 == 1:\n        for j in cycles[i]:\n            for k in range(i):\n                p[j[k]] = j[(k + (i + 1) // 2) % i]\n    else:\n        if len(cycles[i]) % 2 == 1:\n            print(-1)\n            return\n        for j in range(0, len(cycles[i]), 2):\n            for k in range(i):\n                p[cycles[i][j][k]] = cycles[i][j + 1][k] \n                p[cycles[i][j + 1][k]] = cycles[i][j][(k + 1) % i]\nprint(' '.join([str(i + 1) for i in p]))\n"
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
