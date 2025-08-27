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
        _SRC = "n,m,k = list(map(int,input().split()))\n\nl = list(map(int,input().split()))\n\nout = 0\nd = 0\n\nwhile m > d:\n    nex = l[d]\n    page = (nex - d - 1)//k\n    add = 1\n    while d + add < m and (page * k) < l[d + add] - d  <= (page + 1) * k:\n        add += 1\n    d += add\n    out += 1\n\nprint(out)\n    \n"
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
