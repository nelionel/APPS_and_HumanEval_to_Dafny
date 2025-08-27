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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nb = [0]\nfor i in range(1, n):\n\tif a[i]*2 <= a[0]:\n\t\tb += [i]\nu=0\nv=0\nfor i in range(n):\n\tif i in b:\n\t\tu += a[i]\n\telse:\n\t\tv += a[i]\nif u > v:\n\tprint(len(b))\n\tfor x in b:\n\t\tprint(x+1, end=' ')\nelse:\n\tprint('0')"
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
