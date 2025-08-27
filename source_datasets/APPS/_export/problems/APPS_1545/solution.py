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
        _SRC = "read = lambda: map(int, input().split())\nn = int(input())\ns = input()\na = list(read())\ndp = [0] * (n + 2)\nmn = [10 ** 4] * (n + 2)\ndp[0] = dp[n + 1] = 1\nmn[n + 1] = 0\nmn[0] = 1\nMax = 1\nmod = 10 ** 9 + 7\nfor i in range(1, n):\n    res = 0\n    cur = 10 ** 4\n    for j in range(i, -1, -1):\n        c = ord(s[j]) - ord('a')\n        cur = min(cur, a[c])\n        if cur < (i - j + 1):\n            break\n        dp[i] = (dp[i] + dp[j - 1]) % mod\n        mn[i] = min(mn[i], mn[j - 1] + 1)\n        Max = max(Max, i - j + 1)\nprint(dp[n - 1])\nprint(Max)\nprint(mn[n - 1])"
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
