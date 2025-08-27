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
        _SRC = "S = input()\nT = input()\nbase = 998244353\ndp = [[0 for _ in range(len(S) + 1)] for _ in range(len(S) + 1)]\nfor j in range(1, len(S) + 1):\n    if (j > len(T)) or (S[0] == T[j - 1]):\n        dp[1][j] = 2\nfor i in range(2, len(S) + 1):\n    for j in range(1, len(S) - i + 1 + 1):\n        if (j > len(T)) or (S[i - 1] == T[j - 1]):\n            dp[i][j] = (dp[i][j] + dp[i - 1][j + 1]) % base\n        if (j + i - 1 > len(T)) or (S[i - 1] == T[j + i - 1 - 1]):\n            dp[i][j] = (dp[i][j] + dp[i - 1][j]) % base\nans = 0\nfor i in range(len(T), len(S) + 1):\n    ans = (ans + dp[i][1]) % base\nprint(ans)"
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
