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
        _SRC = "rd  = lambda: list(map(int, input().split()))\n\nn, = rd()\na = [0] + rd() + [0]\nfor i in range(rd()[0]):\n  x, y = rd()\n  a[x-1] += y-1\n  a[x+1] += a[x]-y\n  a[x  ] = 0\nprint('\\n'.join(map(str, a[1:1+n])))"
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
