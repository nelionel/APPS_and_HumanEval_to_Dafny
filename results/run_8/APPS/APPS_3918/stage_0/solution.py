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
        _SRC = "n, k1, k2 = list(map(int, input().split()))\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nr = sorted([abs(a[i] - b[i]) for i in range(n)], reverse=True)\nfor it in range(k1 + k2):\n    if r[0] == 0:\n        r[0] = 1\n    else:\n        r[0] -= 1\n        for i in range(n - 1):\n            if r[i] < r[i + 1]:\n                r[i], r[i + 1] = r[i + 1], r[i]\nprint(sum(x**2 for x in r))\n"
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
