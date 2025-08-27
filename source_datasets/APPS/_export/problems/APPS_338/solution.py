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
        _SRC = "m = int(input())\nc = list(map(int,input().split()))\nx, y = list(map(int,input().split()))\n\nfor i in range(m):\n\tsb = sum(c[:-i-1])\n\tsi = sum(c[-i-1:])\n\tif x <= sb <= y:\n\t\tif x <= si <= y:\n\t\t\tprint(m-i)\n\t\t\tbreak\nelse:\n\tprint(0)\n"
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
