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
        _SRC = "def mi():\n\treturn map(int, input().split())\n\nn,m = mi()\na = [0]*m\nfor i in range(n):\n\tl,r = mi()\n\tfor i in range(l-1, r):\n\t\ta[i] = 1\nprint (a.count(0))\nfor i in range(m):\n\tif a[i]==0:\n\t\tprint (i+1, end = ' ')"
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
