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
        _SRC = "mod = 10**9 + 7\nn, h = map(int, input().split())\na = list(map(int, input().split()))\ndp = [[0 for j in range(h + 1)] for i in range (n + 1)]\ndp[0][0] = 1\nfor i in range(1, n + 1):\n\tneed = h - a[i - 1]\n\tif need < 0:\n\t\tbreak\n\tif need == 0:\n\t\tdp[i][0] = dp[i - 1][0]\n\telse:\n\t\tdp[i][need] = (dp[i - 1][need] + dp[i - 1][need - 1]) % mod\n\t\tdp[i][need - 1] = (dp[i][need] * need) % mod\nprint(dp[n][0])"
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
