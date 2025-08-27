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
        _SRC = "n, m = list(map(int, input().split()))\nm += 2\nl = []\ndo = False\nfor i in range(n):\n\ts = input().strip()\n\tif s.find('1') != -1 or do:\n\t\tdo = True\n\t\tl.append(s)\nn = len(l)\nif n == 0:\n\tprint(0)\n\treturn\n\n\ndp = []\nfor i in range(n):\n\tdp.append([None] * 2)\n\nfor i in range(n):\n\tR = 0\n\tfor j in range(m):\n\t\tif l[i][j] == '1':\n\t\t\tR = j\n\tL = m - 1\n\tfor j in range(m - 1, -1, -1):\n\t\tif l[i][j] == '1':\n\t\t\tL = j\n\tif i == 0:\n\t\tdp[0][0] = R\n\t\tdp[0][1] = (m - 1 - L)\n\telse:\n\t\tdp[i][0] = min(dp[i - 1][0] + 2 * R, dp[i - 1][1] + (m - 1)) + 1\n\t\tdp[i][1] = min(dp[i - 1][0] + (m - 1), dp[i - 1][1] + 2 * (m - 1 - L)) + 1\n# print(dp)\nprint(dp[-1][0])\n"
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
