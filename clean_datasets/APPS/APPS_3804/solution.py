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
        _SRC = "n, t = map(int, input().split())\ns = bin(n + 2)[2:]\nl = len(s)\n\nif t & (t - 1):\n    ans = 0\nelse:\n    t = t.bit_length()\n    f = [[0] * (l + 1) for i in range(l + 1)]\n    for i in range(l + 1):\n        f[i][0] = f[i][i] = 1\n        for j in range(1, i):\n            f[i][j] = f[i - 1][j - 1] + f[i - 1][j]\n\n    ans = c = 0\n    for i in range(l):\n        if s[i] == '1':\n            if t - c <= l - i - 1:\n                ans += f[l - i - 1][t - c]\n            c += 1\n    if t == 1: ans -= 1\nprint(ans)"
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
