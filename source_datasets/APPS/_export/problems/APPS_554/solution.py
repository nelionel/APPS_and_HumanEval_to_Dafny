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
        _SRC = "n, m = list(map(int, input().split()))\na = [0] + list(map(int, input().split()))\npr = [0 for i in range(len(a))]\nfor i in range(1, len(a)):\n    pr[i] = pr[i - 1] + a[i]\n\nans = 0\nfor i in range(m):\n    l, r = list(map(int, input().split()))\n    cur = pr[r] - pr[l - 1]\n    if cur >= 0:\n        ans += cur\n\nprint(ans)\n\n"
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
