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
        _SRC = "def max(a, b):\n\tif a > b:\n\t\treturn a\n\telse:\n\t\treturn b\nn, k = map(int, input().split())\nx = [int(t) for t in input().split()]\ny = [int(t) for t in input().split()]\nf, s = 0, 0\nfor i in range(n):\n    f = max(0, x[i] + f - k * y[i])\n    s = max(0, y[i] + s - k * x[i])\n    if f > k or s > k:\n        print('NO')\n        return\nprint('YES')"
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
