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
        _SRC = "mod = 10 ** 9 + 7\nn = int(input())\nh = list([int(x) - 1 for x in input().split()])\nans = x = 0\nfor i in range(n):\n    ans += h[i] + min(h[i], h[i - 1]) * x\n    if i < n - 1:\n        x *= min(h[i - 1], h[i], h[i + 1])\n        x += min(h[i], h[i + 1])\n    ans %= mod\n    x %= mod\nprint(ans)\n"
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
