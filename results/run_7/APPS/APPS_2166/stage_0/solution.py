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
        _SRC = "input()\nt = list(map(int, input().split()))\ns, m = 0, 1000000007\np = {i for i, q in enumerate(t, 1) if q == -1}\nn, k = len(p), len(p - set(t))\nd, c = 2 * (n & 1) - 1, 1\nfor j in range(n + 1):\n    d = -d * max(1, j) % m\n    if n - j <= k:\n        s += c * d\n        c = c * max(1, n - j) * pow(k - n + j + 1, m - 2, m) % m\nprint(s % m)"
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
