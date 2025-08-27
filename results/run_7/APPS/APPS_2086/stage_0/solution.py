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
        _SRC = "n = int(input())\na = [int(i) for i in input().split()]\ns, f = [int(i) for i in input().split()]\na = a + a\nln = f - s\nans = sum(a[:ln])\nmx = ans\nh = s\nfor i in range(n - 1):\n    ans = ans - a[i] + a[i + ln]\n    if ans > mx:\n        ans = mx\n        k = s + (n - (i + 2) + 1)\n        if k > n:\n            k -= n  \n        h = k\n    elif ans == mx:\n        k = s + (n - (i + 2) + 1)\n        if k > n:\n            k -= n    \n        h = min(h, k)\nprint(h)\n"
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
