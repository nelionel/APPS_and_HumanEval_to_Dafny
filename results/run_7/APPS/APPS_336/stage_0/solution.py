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
        _SRC = "n, a, b, c, d= [int(i) for i in input().split()]\no = 0\nfor i in range(1, n+1):\n\tif i+b-c>0 and i+b-c<=n:\n\t\tif i+a-d>0 and i+a-d<=n:\n\t\t\tif i+a+b-c-d>0 and i+a+b-c-d<=n:\n\t\t\t\to+=1\nprint(o*n)\n"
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
