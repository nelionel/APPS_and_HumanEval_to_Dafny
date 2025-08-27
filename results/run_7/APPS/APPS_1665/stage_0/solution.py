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
        _SRC = "#!/usr/bin/env python\n#-*- coding:utf-8 -*-\n\n# Code by H~$~C\n\nfrom sys import stdin\ninput = stdin.readline\nimport math\n\nn = int(input())\nG = [[] for i in range(n + 1)]\nfor i in range(n - 1):\n  u, v = map(int, input().split())\n  G[u].append([v, i])\n  G[v].append([u, i])\n\nans = [-1] * (n + 1)\n\nfor u in range(1, n + 1):\n  if (len(G[u]) >= 3):\n    for j in range(len(G[u])):\n      ans[G[u][j][1]] = j\n    cnt = len(G[u])\n    for j in range(n - 1):\n      if (ans[j] == -1):\n        ans[j] = cnt\n        cnt += 1\n    for j in range(n - 1):\n      print(ans[j])\n    return\n\nfor i in range(n - 1):\n  print(i)"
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
