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
        _SRC = "n, k = map(int, input().split())\nt = list(map(int, input()))\np, d = 1, 10 ** 9 + 7\ns, f = 0, [1] * n\nfor i in range(2, n): f[i] = (i * f[i - 1]) % d\nc = lambda a, b: 0 if a > b else (f[b] * pow(f[a] * f[b - a], d - 2, d)) % d\nif k:\n    u = [0] * (n + 1)\n    p = [1] * (n + 1)\n    for i in range(n):\n        u[i] = (p[i] * c(k - 1, n - 2 - i) + u[i - 1]) % d\n        p[i + 1] = (10 * p[i]) % d\n    for i in range(n): \n        v = u[n - 2 - i] + p[n - 1 - i] * c(k, i)\n        s = (s + t[i] * v) % d\nelse:\n    for i in t: s = (s * 10 + i) % d\nprint(s)"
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
