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
        _SRC = "from sys import stdin\ninput = stdin.readline\n\na = sorted([int(i) for i in input().split()])\nn = int(input())\nb = sorted([int(i) for i in input().split()])\n\nc = []\nfor i in range(n):\n    c += [[b[i] - a[j], i] for j in range(6)]\nc.sort()\n\nd = [0] * n\ne = 0\n\nans = 10 ** 10\n\nu = 0\nfor i in range(len(c)):\n    while u < len(c) and e < n:\n        x = c[u][1]\n        if d[x] == 0:\n            e += 1\n        d[x] += 1\n        u += 1\n\n    if e == n:\n        ans = min(ans, c[u - 1][0] - c[i][0])\n\n    x = c[i][1]\n    d[x] -= 1\n    if d[x] == 0:\n        e -= 1\n\nprint(ans)\n        \n        \n"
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
