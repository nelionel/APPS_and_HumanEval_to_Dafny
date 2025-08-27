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
        _SRC = "n = int(input())\na = [tuple(map(int, input().split())) for i in range(n)]\n\na = [(y, x, k) for x, y, k in a]\na.sort(reverse=True)\ndp = [[-1] * (n + 1) for i in range(n)]\n\ndef f(i, j):\n    if i < 0 or j < -1: return 0\n    if dp[i][j] == -1:\n        y, x, k = a[i]\n        dp[i][j] = f(i - 1, j) + max(0, x - k * y)\n        if 0 <= j < k: dp[i][j] = max(dp[i][j], x - j * y + f(i - 1, j - 1))\n    return dp[i][j]\n\nprint(max(f(n - 1, j) for j in range(-1, n)))\n"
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
