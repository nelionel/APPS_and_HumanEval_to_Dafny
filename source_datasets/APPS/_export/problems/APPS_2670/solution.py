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
        _SRC = "from collections import defaultdict as dd\n\ndef find(a, b):\n n = len(a)\n m = len(b)\n\n dp = [[0]*(m+1) for i in range(n+1)]\n\n for i in range(n-1,-1, -1):\n  for j in range(m-1, -1, -1):\n   if a[i] == b[j]:\n    dp[i][j] = dp[i+1][j+1] + 1\n\n mx = dd(int)\n ans = 0\n for i in range(n-1, -1, -1):\n  for j in range(m-1, -1, -1):\n   a = mx[(i+1, j)]\n   b = mx[(i, j+1)]\n   mx[(i, j)] = max([dp[i][j], a, b])\n\n for i in range(n):\n  for j in range(m):\n   c = dp[i][j]\n   nxt = mx[(i+c, j+c)]\n   cur = c + nxt\n   ans = max(ans, cur)\n   \n return 2*ans\nfor case in range(int(input())):\n a, b = input().split()\n b = b[-1::-1]\n\n ans = find(a, b)\n print(ans)\n"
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
