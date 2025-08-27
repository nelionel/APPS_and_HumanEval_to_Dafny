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
        _SRC = "px, py, vx, vy, a, b, c, d = map(int, input().split())\n\nvl = (vx**2 + vy**2)**0.5\nvx /= vl\nvy /= vl\n\nprint(px + vx * b, py + vy * b)\n\nprint(px - vy * a / 2, py + vx * a / 2)\nprint(px - vy * c / 2, py + vx * c / 2)\nprint(px - vy * c / 2 - vx * d, py + vx * c / 2 - vy * d)\n\nprint(px + vy * c / 2 - vx * d, py - vx * c / 2 - vy * d)\nprint(px + vy * c / 2, py - vx * c / 2)\nprint(px + vy * a / 2, py - vx * a / 2)"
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
