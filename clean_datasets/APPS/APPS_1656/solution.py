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
        _SRC = "s = input()\nn = len(s)\np = [0] * (n+1)\nfor x in range(1, n):\n\ty = 0\n\tif s[x] == 'v' and s[x-1] == 'v':\n\t\ty = 1\n\tp[x+1] = p[x] + y\nq = 0\nsol = 0\nfor x in range(n-3, -1, -1):\n\tif s[x+1] == 'v' and s[x+2] == 'v':\n\t\tq += 1\n\tif s[x] == 'o':\n\t\tsol += q*p[x]\nprint(sol)\n"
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
