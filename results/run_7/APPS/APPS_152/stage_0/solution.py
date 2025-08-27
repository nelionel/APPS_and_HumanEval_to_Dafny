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
        _SRC = "n, m, k = list(map(int, input().split()))\nx, s = list(map(int, input().split()))\nt = list(map(int, input().split()))\npr = list(map(int, input().split()))\nt2 = list(map(int, input().split()))\npr2 = list(map(int, input().split()))\nmass1 = []\nminans = 10**20\nfor i in range(m):\n    mass1.append((pr[i], t[i]))\nmass1.sort()\nmass1 = [(0, x)] + mass1\npr2 = [0] + pr2\nt2 = [0] + t2\nuk1 = len(mass1) - 1\nuk2 = 0\nmaxw = 0\nfor uk1 in range(len(mass1) - 1, -1, -1):\n    if (s < mass1[uk1][0]):\n        continue\n    while (uk2 < len(pr2) and mass1[uk1][0] + pr2[uk2] <= s):\n        maxw = max(maxw, t2[uk2])\n        uk2 += 1\n    uk2 -= 1\n    minans = min(minans, (n - maxw) * mass1[uk1][1])\nprint(minans)\n"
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
