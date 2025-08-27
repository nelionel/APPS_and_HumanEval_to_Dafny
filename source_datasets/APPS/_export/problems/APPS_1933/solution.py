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
        _SRC = "n, m, k = map(int, input().split())\na = [[] for i in range(m)]\nfor i in range(n):\n    b = [int(x) for x in input().split()]\n    for j in range(m):\n        a[j].append(b[j])\ns = 0\np = 0\nfor i in range(m):\n    a[i].append(0)\nfor i in a:\n    d = 0\n    ma = 0\n    ans = 0\n    cur = sum(i[:k - 1])\n    for j in range(k - 1, n):\n        if i[j]:\n            cur += 1\n        if cur > ma:\n            ma = cur\n            ans = d\n        cur -= i[j - k + 1]\n        d += i[j - k + 1]\n    s += ma\n    p += ans\nprint(s, p)"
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
