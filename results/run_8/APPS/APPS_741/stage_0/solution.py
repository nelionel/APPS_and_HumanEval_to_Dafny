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
        _SRC = "def ii():\n    return int(input())\ndef mi():\n    return map(int, input().split())\ndef li():\n    return list(mi())\n\nn, M = mi()\na = [0] + li() + [M]\nn = len(a)\nans = 0\np = [0] * n\nq = [0] * n\nfor i in range(1, n):\n    p[i] = p[i - 1]\n    q[i] = q[i - 1]\n    if i % 2 == 0:\n        p[i] += a[i] - a[i - 1]\n    else:\n        q[i] += a[i] - a[i - 1]\n\nans = q[-1]\nfor i in range(1, n):\n    if a[i] == a[i - 1] + 1:\n        continue\n    if i % 2 == 0:\n        ans = max(ans, q[i] + 1 + p[-1] - p[i], q[i] + a[i] - a[i - 1] - 1 + p[-1] - p[i])\n    else:\n        ans = max(ans, q[i] - 1 + p[-1] - p[i], q[i] - (a[i] - a[i - 1] - 1) + p[-1] - p[i])\nprint(ans)"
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
