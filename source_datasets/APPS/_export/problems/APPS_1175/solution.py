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
        _SRC = "MOD = 10**9 + 7\nl, r = map(int, input().split())\n\ndef func(x, y):\n\tif y == 0:\n\t\treturn 1\n\tdp = [[0 for _ in range(6)] for _ in range(61)]\n\tdp[60][0] = 1\n\tfor i in range(59, -1, -1):\n\t\tif (y>>i) & 1 == 0 and (x>>i) & 1 == 0:\n\t\t\tdp[i][0] = dp[i+1][0]\n\t\t\tdp[i][1] = dp[i+1][1]\n\t\t\tdp[i][2] = dp[i+1][2]\n\t\t\tdp[i][3] = (dp[i+1][3]*2) % MOD\n\t\t\tdp[i][4] = dp[i+1][4]\n\t\t\tdp[i][5] = (dp[i+1][1] + dp[i+1][3] + dp[i+1][5]*3) % MOD\n\t\telif (y>>i) & 1 == 1 and (x>>i) & 1 == 1:\n\t\t\tdp[i][0] = 0\n\t\t\tdp[i][1] = 0\n\t\t\tdp[i][2] = (dp[i+1][0] + dp[i+1][2]) % MOD\n\t\t\tdp[i][3] = (dp[i+1][1] + dp[i+1][3]) % MOD\n\t\t\tdp[i][4] = (dp[i+1][4]*2) % MOD\n\t\t\tdp[i][5] = (dp[i+1][4] + dp[i+1][5]*3) % MOD\n\t\telif (y>>i) & 1 == 1 and (x>>i) & 1 == 0:\n\t\t\tdp[i][0] = 0\n\t\t\tdp[i][1] = (dp[i+1][0] + dp[i+1][1]) % MOD\n\t\t\tdp[i][2] = dp[i+1][2]\n\t\t\tdp[i][3] = (dp[i+1][2] + dp[i+1][3]*2) % MOD\n\t\t\tdp[i][4] = (dp[i+1][0] + dp[i+1][2] + dp[i+1][4]*2) % MOD\n\t\t\tdp[i][5] = (dp[i+1][1] + dp[i+1][3] + dp[i+1][4] + dp[i+1][5]*3) % MOD\n\t\telif (y>>i) & 1 == 0 and (x>>i) & 1 == 1:\n\t\t\tdp[i][0] = 0\n\t\t\tdp[i][1] = 0\n\t\t\tdp[i][2] = 0\n\t\t\tdp[i][3] = (dp[i+1][1] + dp[i+1][3]) % MOD\n\t\t\tdp[i][4] = dp[i+1][4]\n\t\t\tdp[i][5] = (dp[i+1][5]*3) % MOD\n\n\treturn (sum(dp[0]))%MOD\n\nprint(func(l, r))"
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
