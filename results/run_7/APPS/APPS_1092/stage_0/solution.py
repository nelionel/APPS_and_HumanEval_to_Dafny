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
        _SRC = "n, m = map(int, input().split())\nt = sorted(map(int, input().split()))\nf, d = [1] * (n + 1), 1000000007\nfor i in range(2, n + 1): f[i] = (f[i - 1] * i) % d\np, q = 0, (f[t[0] - 1] * f[n - t[-1]]) % d\nfor i in range(m - 1):\n    l = t[i + 1] - t[i] - 1\n    q = (q * f[l]) % d\n    if l > 1: p += l - 1\nprint(pow(2, p, d) * f[n - m] * pow(q, d - 2, d) % d)"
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
