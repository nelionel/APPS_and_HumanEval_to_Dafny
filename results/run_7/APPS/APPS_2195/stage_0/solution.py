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
        _SRC = "t = int(input())\nfor _ in range(t):\n\tx,y = map(int,input().split())\n\ta,b = map(int,input().split())\n\twynik = 0\n\tif b <= 2*a:\n\t\tc = min(x,y)\n\t\twynik += b*c\n\t\twynik += (max(x,y)-c)*a\n\telse:\n\t\twynik = a*(x+y)\n\tprint(wynik)"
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
