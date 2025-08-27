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
        _SRC = "def bel(mask, bit):\n    return (mask & (1 << bit)) != 0\nread = lambda: map(int, input().split())\nn, k = read()\nf = [0] * 100\nfor i in range(n):\n    cur = int(''.join(input().split()), 2)\n    cur ^= (1 << k) - 1\n    f[cur] = 1\nans = 'NO'\nif k == 1:\n    if f[1]:\n        ans = 'YES'\nif k == 2:\n    f1 = f2 = 0\n    for i in range(4):\n        if f[i]:\n            if bel(i, 0): f1 = 1\n            if bel(i, 1): f2 = 1\n    if f1 and f2:\n        ans = 'YES'\nif k == 3:\n    p = [0] * 3\n    for i in range(8):\n        if f[i]:\n            for j in range(3):\n                if bel(i, j): p[j] = 1\n    for i in range(8):\n        if f[i]:\n            if bel(i, 0) and bel(i, 1) and p[2]: ans = 'YES'\n            if bel(i, 0) and p[1] and bel(i, 2): ans = 'YES'\n            if p[0] and bel(i, 1) and bel(i, 2): ans = 'YES'\nif k == 4:\n    for i in range(16):\n        if f[i]:\n            for j in range(16):\n                if f[j]:\n                    if (i | j) == 15:\n                        ans = 'YES'\nprint(ans)"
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
