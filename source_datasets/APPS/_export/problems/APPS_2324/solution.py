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
        _SRC = "s = input()\nn = len(s)\n\ndp = [[0 for i in range(n - le + 1)] for le in range(n + 1)]\nans = [0 for i in range(n + 1)]\n\nfor le in range(1, n + 1):\n    for l in range(0, n - le + 1):\n        r = l + le\n        if s[l] != s[r - 1]:\n            continue\n        if le == 1:\n            dp[1][l] = 1\n            ans[1] += 1\n        elif le == 2:\n            ans[2] += 1\n            dp[2][l] = 2\n        elif dp[le - 2][l + 1]:\n            v = 1\n            m = (l + r) // 2\n            st = m + 1 if le & 1 else m\n            le2 = m - l\n            q = dp[le2][l]\n            if q:\n                v = q + 1\n\n            ans[v] += 1\n            dp[le][l] = v\n\n\nfor i in range(n - 1, 0, -1):\n    ans[i] += ans[i + 1]\n\nprint(*ans[1:])\n"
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
