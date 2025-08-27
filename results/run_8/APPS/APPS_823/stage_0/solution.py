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
        _SRC = "3\n\nfrom math import sin, cos, pi, atan2\n\nx, y = tuple(map(int, input().split()))\nif (x, y) in ((0, 0), (1, 0)):\n    print(0)\nelif x >= 1 and -x + 1 < y <= x:\n    print(1 + 4 * (x - 1))\nelif x < 0 and x <= y < -x:\n    print(3 + 4 * (-x - 1))\nelif y > 0 and -y <= x < y:\n    print(2 + 4 * (y - 1))\nelse:\n    print(-4 * y)\n"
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
