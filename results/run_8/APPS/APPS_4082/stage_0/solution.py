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
        _SRC = "n = int(input())\nmass = list(map(int, input().split()))\nleft = [1] * n\nright = [1] * n\nfor i in range(1, n):\n    if mass[i] > mass[i - 1]:\n        left[i] = left[i - 1] + 1\nfor i in range(n - 2, -1, -1):\n    if mass[i] < mass[i + 1]:\n        right[i] = right[i + 1] + 1\nmx = 1\nfor i in range(n):\n    if i == 0:\n        mx = max(right[0], mx)\n    elif i == n - 1:\n        mx = max(mx, left[n - 1])\n    elif mass[i + 1] > mass[i - 1]:\n        mx = max(mx, left[i - 1] + right[i + 1])\n    mx = max(mx, left[i])\n    mx = max(mx, right[i])\nprint(mx)\n"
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
