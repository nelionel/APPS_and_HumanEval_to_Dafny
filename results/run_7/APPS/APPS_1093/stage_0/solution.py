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
        _SRC = "def main():\n    n, m = [int(i) for i in input().split()]\n    d = [list(input()) for i in range(n)]\n    \n    a = [0] * m\n    for i in range(m):\n        for j in range(n):\n            if d[j][i] == '*':\n                a[i] += 1\n    \n    x = y = 0\n    for i in range(1, m):\n        if a[i] > a[i - 1]: x = max(x, a[i] - a[i - 1])\n        else: y = max(y, a[i - 1] - a[i])\n    \n    print(x, y)\n    \n    \nmain()"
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
