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
        _SRC = "n = int(input())\na = [int(i) for i in input().split()]\nc = 0\ni = 0\nwhile i < n - 1:\n    x = a[i]\n    y = a[i + 1]\n    while y > 0:\n        x, y = y, x % y\n    if x > 1:\n        a = a[:i + 1] + [1] + a[i + 1:]\n        i += 2\n        c += 1\n        n += 1\n    else:\n        i += 1\nprint(c)\nprint(*a)"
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
