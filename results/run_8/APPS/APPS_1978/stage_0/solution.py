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
        _SRC = "n = int(input())\nINF = 10 ** 18\ng = [[INF for i in range(n)] for _ in range(n)]\nfor i in range(n):\n\ts = input().rstrip()\n\tfor j in range(n):\n\t\tif s[j] == '1':\n\t\t\tg[i][j] = 1\n\tg[i][i] = 0\nfor k in range(n):\n\tfor i in range(n):\n\t\tfor j in range(n):\n\t\t\tg[i][j] = min(g[i][j], g[i][k] + g[k][j])\nm = int(input())\np = [int(i) - 1 for i in input().split()]\nptr = 1\nans = [p[0]]\nwhile ptr + 1 < len(p):\n\ts = ans[-1]\n\tif g[s][p[ptr]] + 1 != g[s][p[ptr + 1]]:\n\t\tans.append(p[ptr])\n\tptr += 1\nans.append(p[-1])\nprint(len(ans))\nfor i in ans:\n\tprint(i + 1, end=\" \")"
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
