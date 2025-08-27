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
        _SRC = "import sys\n\nR,x,y,s,t = list(map(int,input().split()))\n\nif (s-x)**2 + (t-y)**2 > R*R:\n    print(x,y,R)\n    return\n\ndx = x - s\ndy = y - t\nr = (dx**2 + dy**2)**.5\n\nif abs(r)<1e-9:\n    dx = 1\n    dy = 0\nelse:\n    dx /= r\n    dy /= r\n\na = s + dx*(R + r)/2\nb = t + dy*(R + r)/2\n\nprint(a,b,(R+r)/2)\n\n"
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
