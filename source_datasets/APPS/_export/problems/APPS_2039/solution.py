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
        _SRC = "'''input\n4\n1 5 2 5\n'''\nn = int(input())\na = list(map(int, input().split()))\nt = 0\nfor x in range(1, n-1):\n\tif a[x] > a[x-1] and a[x] > a[x+1]:\n\t\tt += 1\n\telif a[x] < a[x-1] and a[x] < a[x+1]:\n\t\tt += 1\nprint(t)"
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
