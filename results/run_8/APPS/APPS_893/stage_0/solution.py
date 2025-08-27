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
        _SRC = "f = lambda: map(int, input().split())\nm = 1000000007\n\nd, n = f()\nt = list(f())\np = [[] for i in range(n)]\nfor j in range(n - 1):\n    u, v = f()\n    u -= 1\n    v -= 1\n    p[u].append(v)\n    p[v].append(u)\n\ndef g(u, x, a, b, q):\n    k = 1\n    for v in p[u]:\n        if a < t[v] <= b or t[v] == a and v > q:\n            if v != x: k += k * g(v, u, a, b, q) % m\n    return k\n\n\ns = 0\nfor q in range(n):\n    a = t[q]\n    b = a + d\n    s += g(q, -1, a, b, q)\n\nprint(s % m)"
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
