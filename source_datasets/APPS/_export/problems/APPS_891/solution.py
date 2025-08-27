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
        _SRC = "n, k = map(int, input().split())\na = list(input()) * 2\n\niter1 = [0] * (2 * n)\niter2 = [0] * (2 * n)\nchanges = 0\nfor i in range(1, 2 * n):\n    if a[i] != a[i - 1]:\n        changes += 1\n    else:\n        changes = 0\n    iter1[i] = changes\nchanges = 0\nfor i in range(2 * n - 2, -1, -1):\n    if a[i] != a[i + 1]:\n        changes += 1\n    else:\n        changes = 0\n    iter2[i] = changes\n\niters = [min(iter1[n + i], iter2[i]) for i in range(n)]\nfor i in range(n):\n    if iters[i] > n // 2:\n        iters[i] = 10 ** 9 + 1\n    it = min(iters[i], k)\n    if it % 2 != 0:\n        if a[i] == \"B\":\n            a[i] = \"W\"\n        else:\n            a[i] = \"B\"\nprint(\"\".join(a[:n]))"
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
