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
        _SRC = "def check(k):\n    anew = [a[i] + (i + 1) * k for i in range(n)]\n    anew.sort()\n    asum = sum(anew[:k])\n    if asum <= s:\n        return asum\n    else:\n        return 0\n\n\nn, s = [int(i) for i in input().split()]\na = [int(i) for i in input().split()]\nmin_sum = 0\nL = 0\nR = n + 1\nwhile R - L > 1:\n    m = (L + R) // 2\n    res = check(m)\n    if res:\n        L = m\n        min_sum = res\n    else:\n        R = m\nprint(L, min_sum)\n"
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
