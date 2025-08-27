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
        _SRC = "n,m = map(int,input().split())\n\nmin_i = 1\nmax_i = n\n\nfor i in range(m):\n    l,r = map(int,input().split())\n    min_i = max(min_i,l)\n    max_i = min(max_i,r)\n\nif max_i-min_i>=0:\n    print(max_i-min_i+1)\nelse:\n    print(0)"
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
