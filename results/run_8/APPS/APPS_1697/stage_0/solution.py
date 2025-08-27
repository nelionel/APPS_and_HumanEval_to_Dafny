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
        _SRC = "#!/usr/bin/env python\n\nimport sys\n\nsys.setrecursionlimit(10000)\n\nn, m = list(map(int, input().split(' ')))\n\ndef neighbors(i, j):\n    return [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]\n\ndef valid(i, j):\n    nonlocal n, m\n    if i < 0 or i >= n or j < 0 or j >= m:\n        return False\n    return True\n\ndef dfs(f, i, j):\n    color = f[i][j]\n    f[i][j] = color.lower()\n    c = 0\n    for n, m in neighbors(i, j):\n        if valid(n, m):\n            if f[n][m] == color:\n                cycle_found = dfs(f, n, m)\n                if cycle_found:\n                    return True\n            elif f[n][m] == color.lower():\n                c += 1\n    if c > 1:\n        return True\n\n    f[i][j] = None\n\n    return False\n\nf = []\nfor i in range(n):\n    f.append(list(input().strip()))\n\nfor i in range(n):\n    for j in range(m):\n        if f[i][j]:\n            cycle_found = dfs(f, i, j)\n            if cycle_found:\n                print(\"Yes\")\n                return\n\nprint(\"No\")\n"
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
