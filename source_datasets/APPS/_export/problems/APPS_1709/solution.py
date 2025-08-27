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
        _SRC = "INF = 10 ** 18\nMX_SZ = 112\ndp = [[[INF for k in range (MX_SZ)] for j in range (MX_SZ)] for i in range (MX_SZ)]\nbest = [[[(INF, INF) for k in range (MX_SZ)] for j in range (MX_SZ)] for i in range (MX_SZ)]\n\ndef read():\n    return [int(x) for x in input().split()]\n\nn, m, k_res = read()\narr = read()\ncost = []\nfor i in range (n):\n    cost.append(read())\ndp[0][0][MX_SZ - 1] = 0 #[trees painted][group amount][last color]\nbest[0][0][0] = (0, MX_SZ - 1)\n#print(best[0][0][0][1])\n#return\nfor i in range (1, n + 1):\n    clr = arr[i - 1]\n    if clr == 0:\n        for j in range (1, k_res + 1):\n            for k in range (1, m + 1):\n                dp[i][j][k] = dp[i - 1][j][k] + cost[i - 1][k - 1]\n                if k == best[i - 1][j - 1][0][1]:\n                    dp[i][j][k] = min(dp[i][j][k], best[i - 1][j - 1][1][0] + cost[i - 1][k - 1])\n                else:\n                    dp[i][j][k] = min(dp[i][j][k], best[i - 1][j - 1][0][0] + cost[i - 1][k - 1])\n                if dp[i][j][k] < best[i][j][0][0]:\n                    best[i][j][1] = best[i][j][0]\n                    best[i][j][0] = (dp[i][j][k], k)\n                elif dp[i][j][k] < best[i][j][1][0]:\n                    best[i][j][1] = (dp[i][j][k], k)\n    else:\n        for j in range (1, n + 1):\n            dp[i][j][clr] = dp[i - 1][j][clr]\n            if clr == best[i - 1][j - 1][0][1]:\n                dp[i][j][clr] = min(dp[i][j][clr], best[i - 1][j - 1][1][0])\n            else:\n                dp[i][j][clr] = min(dp[i][j][clr], best[i - 1][j - 1][0][0])\n            best[i][j][0] = (dp[i][j][clr], clr)\nans = INF\nfor k in range (1, m + 1):\n    if dp[n][k_res][k] < ans:\n        ans = dp[n][k_res][k]\nif ans == INF:\n    ans = -1\nprint(ans)\n\n\n\n"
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
