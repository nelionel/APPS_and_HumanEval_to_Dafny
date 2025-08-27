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
        _SRC = "def f(a, ind):\n    if a[ind] == 0:\n        return -1\n    k = a[ind] // 14\n    x = a[ind] % 14\n    b = a[:]\n    b[ind] = 0\n    for j in range(14):\n        b[j] += k\n    for j in range(ind + 1, ind + x + 1):\n        j1 = j % 14\n        b[j1] += 1\n    res = 0\n    for j in range(14):\n        if b[j] % 2 == 0:\n            res += b[j]\n    return res\na = list(map(int, input().split()))\nans = 0\nfor i in range(14):\n    cur = f(a, i)\n    ans = max(ans, cur)\nprint(ans)"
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
