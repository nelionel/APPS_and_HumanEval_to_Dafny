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
        _SRC = "a, b, c, d = list(map(int, input().split(' ')))\n\nans = -(d+1) * (d+2) * (d+3) // 6\nfor l1 in range(0, d+1):\n    minx = min(d-l1, a-b-c+l1)\n    if minx < 0:\n        continue;\n    else:\n        ans += (minx + 1) * (minx + 2) // 2\n\na, b, c = b, c, a\nfor l1 in range(0, d+1):\n    minx = min(d-l1, a-b-c+l1)\n    if minx < 0:\n        continue;\n    else:\n        ans += (minx + 1) * (minx + 2) // 2\n\na, b, c = b, c, a\nfor l1 in range(0, d+1):\n    minx = min(d-l1, a-b-c+l1)\n    if minx < 0:\n        continue;\n    else:\n        ans += (minx + 1) * (minx + 2) // 2\n\nprint(-ans)\n"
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
