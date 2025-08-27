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
        _SRC = "from math import sqrt\n\na, b, c = list(map(int, input().split()))\n# a, b, c = 2, 5, 3\n\nV1 = a ** 3 * sqrt(2) / 12\nV2 = sqrt(2) * (b ** 3) / 6\nV3 = ((5 + sqrt(5)) / 24) * (c ** 3)\n\nprint(V1 + V2 + V3)\n"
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
