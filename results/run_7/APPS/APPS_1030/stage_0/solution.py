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
        _SRC = "n, p, k = map(int, input().split())\n\nif (p - k) > 1:\n\tprint('<<', end = ' ')\n\nfor i in range(p - k, p):\n\tif (i > 0):\n\t\tprint(i, end = ' ')\n\nprint('(' + str(p) + ')', end = ' ')\n\nfor i in range(p + 1, p + k + 1):\n\tif (i < (n + 1)):\n\t\tprint(i, end = ' ')\n\nif (p + k) < n:\n\tprint('>>', end = ' ')"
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
