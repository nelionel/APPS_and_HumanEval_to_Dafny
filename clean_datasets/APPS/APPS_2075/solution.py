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
        _SRC = "n, m = list(map(int, input().split()))\ns = input()\nmod = 10 ** 9 + 7\nc = b = 0\nfor x in s:\n    c += (x == '(') * 2 - 1\n    b = min(c, b)\nd = [[1]]\nfor i in range(n - m):\n    nd = d[-1][1:] + [0] * 2\n    for j in range(1, i + 2):\n        nd[j] = (nd[j] + d[-1][j-1]) % mod\n    d.append(nd)\nans = 0\nfor i in range(n - m + 1):\n    l = n - m - i\n    for j in range(-b, min(l - c, i) + 1):\n        ans = (ans + d[i][j] * d[l][j + c]) % mod\nprint(ans)\n"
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
