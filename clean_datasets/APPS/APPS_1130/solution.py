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
        _SRC = "n, m, k = input().split(' ')\nn = int(n)\nm = int(m)\nk = int(k)\nind = []\npre = []\n\nfor _ in range(n):\n    s = input()\n    ind.append([])\n    for i, c in enumerate(s):\n        if c == '1':\n            ind[-1].append(i)\n\nfor i in range(n):\n    pre.append([])\n    for j in range(k + 1):\n        pre[i].append([])\n        if len(ind[i]) > j:\n            pre[i][j] = ind[i][-1] - ind[i][0] + 1\n        else:\n            pre[i][j] = 0\n            continue\n        for x in range(j + 1):\n            y = len(ind[i]) - 1 - j + x\n\n            if y >= x and ind[i][y] - ind[i][x] + 1 < pre[i][j]:\n                pre[i][j] = ind[i][y] - ind[i][x] + 1\ndp = [[]]\n\nfor i in range(k + 1):\n    dp[0].append(pre[0][i])\n\n\nfor i in range(1, n):\n    dp.append([])\n    for j in range(0, k + 1):\n        dp[i].append(pre[i][j] + dp[i - 1][0])\n        for z in range(j + 1):\n            dp[i][j] = min(dp[i][j], dp[i - 1][z] + pre[i][j - z])\n\nprint(dp[n - 1][k])\n"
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
