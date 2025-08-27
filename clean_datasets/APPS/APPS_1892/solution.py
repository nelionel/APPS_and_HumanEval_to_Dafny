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
        _SRC = "n = int(input())\ndp = [0] * (n + 1)\nmaxlev = 0\nmod = 1000000007\nlst = \"s\"\ndp[0] = 1\nfor i in range(n):\n  s = input()\n  if lst == \"f\":\n    for j in reversed(range(1, maxlev+2)):\n      dp[j] = dp[j-1]\n    maxlev += 1\n    dp[0] = 0\n  else:\n    sum = 0\n    for j in reversed(range(0, maxlev+1)):\n      sum = (sum + dp[j]) % mod\n      dp[j] = sum\n  lst = s\nres = 0\nfor i in range(0, maxlev + 1):\n  res = (res + dp[i]) % mod\nprint(res)"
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
