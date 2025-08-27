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
        _SRC = "n, s = list(map(int, input().split()))\na = list(map(int, input().split()))\n\ntotal = sum(a)\n\nans = []\nfor i in range(n):\n    high = s - (total - a[i])\n    low = s - (n - 1)\n    \n    cur = 0\n    if low <= a[i]:\n        cur += a[i] - low\n    if high > 0:\n        cur += high - 1\n\n    ans.append(cur)\n\nprint(' '.join(map(str, ans)))\n"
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
