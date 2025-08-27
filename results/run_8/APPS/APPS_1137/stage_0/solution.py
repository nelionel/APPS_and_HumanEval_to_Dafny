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
        _SRC = "n, m, k = map(int, input().split())\ns, t = input(), input()\n\nn += 1\nm += 1\n\np = [i for i in range(n * m - n) if (i + 1) % n]\nr = p[::-1]\n\nd = [0] * n * m\n\nfor i in p:\n    if s[i % n] == t[i // n]: d[i] = d[i - n - 1] + 1\n\nf = d[:]\n\nfor y in range(k - 1):\n    for i in p: f[i] = max(f[i], f[i - 1], f[i - n])\n    for i in r: f[i] = f[i - d[i] * (n + 1)] + d[i]\n\nprint(max(f))"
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
