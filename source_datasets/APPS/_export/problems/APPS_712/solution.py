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
        _SRC = "a = input().split()\nn = int(a[0])\np = float(a[1])\nt = int(a[2])\nden = 100 ** t\np = round(p * 100 + 1e-9)\nq = 100 - p\nncr = [1 for i in range(2001)]\nfor i in range(1, t + 1):\n        ncr[i] = ncr[i - 1] * (t - i + 1) // i\nans = 0\nfor i in range(2001):\n        ans += min(i, n) * ncr[i] * (p ** i) * (q ** (t - i)) if t >= i else 0\nans /= den\nprint(ans)\n"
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
