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
        _SRC = "n = input()\ns = [int(x) for x in input().split(' ')]\ng = input()\nA = 0\nB = 0\nfor i in range(len(g)):\n\tif g[i] == 'A':\n\t\tA += s[i]\n\telse:\n\t\tB += s[i]\n\nstartA, startB = A, B\nmaximum = B\n\nfor i in range(len(g)):\n\tif g[i] == 'A':\n\t\tA -= s[i]\n\t\tB += s[i]\n\telse:\n\t\tA += s[i]\n\t\tB -= s[i]\n\tif B > maximum:\n\t\tmaximum = B\n\nA, B = startA, startB\n\nfor i in reversed(range(len(g))):\n\tif g[i] == 'A':\n\t\tA -= s[i]\n\t\tB += s[i]\n\telse:\n\t\tA += s[i]\n\t\tB -= s[i]\n\tif B > maximum:\n\t\tmaximum = B\n\nprint(maximum)"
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
