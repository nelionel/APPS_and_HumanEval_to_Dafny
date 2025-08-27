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
        _SRC = "def read_int():\n    return int(input())\n\n\ndef read_ints():\n    return list(map(int, input().split(' ')))\n\n\na, b, c, d = read_ints()\nans = 0\nm = min(c - b, d - c)\nn = max(c - b, d - c)\nfor delta in range(d - b + 1):\n    right = 0\n    if delta <= m:\n        right = delta + 1\n    elif delta <= n:\n        right = m + 1\n    else:\n        right = d - b - delta + 1\n    left = max(0, b - max(delta + 1, a) + 1)\n    ans += left * right\nprint(ans)\n"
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
