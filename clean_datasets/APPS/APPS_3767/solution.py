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
        _SRC = "f = lambda: list(map(int, input().split()))\nn = int(input())\na, b = f(), f()\n\nd = [[None] * 10001 for i in range(n)]\n\ndef g(i, s):\n    if s <= 0: return (0, s)\n    if i == n: return (1e7, 0)\n\n    if not d[i][s]:\n        x, y = g(i + 1, s - b[i])\n        d[i][s] = min(g(i + 1, s), (x + 1, y + b[i] - a[i]))\n    return d[i][s]\n\nx, y = g(0, sum(a))\nprint(x, y)"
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
