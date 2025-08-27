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
        _SRC = "n, b, a = map(int, input().split())\nA = list(map(int, input().split()))\na0 = a\nans = 0\nfor elem in A:\n\tif a + b == 0:\n\t\tbreak\n\tif elem == 0:\n\t\tif a > 0:\n\t\t\ta -= 1\n\t\t\tans += 1\n\t\telse:\n\t\t\tb -= 1\n\t\t\tans += 1\n\telse:\n\t\tif a == a0:\n\t\t\ta -= 1\n\t\t\tans += 1\n\t\telif b > 0:\n\t\t\tb -= 1\n\t\t\ta += 1\n\t\t\tans += 1\n\t\telse:\n\t\t\ta -= 1\n\t\t\tans += 1\nprint(ans)"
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
