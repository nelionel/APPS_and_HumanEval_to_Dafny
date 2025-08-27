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
        _SRC = "import sys\nn, l, v1, v2, k = list(map(int, input().split()))\nn = (n + k - 1) // k\nif n == 1:\n\tprint(l / v2)\n\treturn\n\nL, R = 0, l\nfor i in range(100):\n\tM = (L + R) / 2\n\tS = l - M\n\tT = M * (n * 2 - 1)- l\n\tif T * v1 > S * v2:\n\t\tR = M\n\telse:\n\t\tL = M\n\nprint(M / v2 + S / v1)\n"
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
