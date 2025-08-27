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
        _SRC = "for _ in range(int(input())):\n\tn, x, y, d = map(int, input().split())\n\ttt = abs(x - y)\n\tif tt % d != 0:\n\t\tans = -1\n\t\tif (y - 1) % d == 0:\n\t\t\tans = (x - 1 + d - 1) // d + (y - 1) // d\n\t\tif (n - y) % d == 0:\n\t\t\tcc = (n - x + d - 1) // d + (n - y) // d\n\t\t\tif ans == -1 or cc < ans:\n\t\t\t\tans = cc\n\t\tprint(ans)\n\telse:\n\t\tprint(tt // d)"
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
