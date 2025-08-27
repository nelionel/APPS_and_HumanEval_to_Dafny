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
        _SRC = "from collections import defaultdict\nn, k = list(map(int, input().split()))\na = [0] + list(map(int, input().split()))\nh = defaultdict(int)\nfor i in range(n):\n\ta[i + 1] ^= a[i]\nfor i in range(n + 1):\n\th[min(a[i] ^ ((1 << k) - 1), a[i])] += 1\nans = 0\nfor x, t in list(h.items()):\n\ta = t // 2\n\tb = t - a\n\tans += a * (a - 1) // 2 + b * (b - 1) // 2\nans = (n * (n + 1)) // 2 - ans\nprint(ans)\n"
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
