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
        _SRC = "for q in range(int(input())):\n    n, k, l = map(int, input().split())\n    line = list(map(int, input().split()))\n    line.append(-1000)\n    dp = [[False] * (2 * k) for i in range(n + 2)]\n    for i in range(2 * k):\n        dp[0][i] = True\n    for i in range(1, n + 2):\n        for j in range(2 * k):\n            if j < k and line[i - 1] + j <= l:\n                if dp[i - 1][(j - 1) % (2 * k)]:\n                    dp[i][j] = True\n                elif dp[i][(j - 1) % (2 * k)]:\n                    dp[i][j] = True\n            if j >= k and line[i - 1] + 2 * k - j <= l:\n                if dp[i - 1][j - 1]:\n                    dp[i][j] = True\n                elif dp[i][j - 1]:\n                    dp[i][j] = True\n    if max(dp[n + 1]) == True:\n        print(\"Yes\")\n    else:\n        print(\"No\")"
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
