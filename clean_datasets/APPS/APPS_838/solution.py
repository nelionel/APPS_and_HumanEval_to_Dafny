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
        _SRC = "read = lambda: map(int, input().split())\nn, m = read()\na = [list(read()) for i in range(n)]\nans = n * m\nfor i in range(n):\n    cnt0 = a[i].count(0)\n    cnt1 = a[i].count(1)\n    if cnt0 > 1: ans += (2 ** cnt0 - cnt0 - 1)\n    if cnt1 > 1: ans += (2 ** cnt1 - cnt1 - 1)\nfor i in range(m):\n    cnt0 = sum(a[j][i] == 0 for j in range(n))\n    cnt1 = sum(a[j][i] == 1 for j in range(n))\n    if cnt0 > 1: ans += (2 ** cnt0 - cnt0 - 1)\n    if cnt1 > 1: ans += (2 ** cnt1 - cnt1 - 1)\nprint(ans)"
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
