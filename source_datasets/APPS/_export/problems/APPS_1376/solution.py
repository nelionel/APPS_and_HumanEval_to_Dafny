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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\ns = d = 0\nm = {i: [] for i in range(1, n + 1)}\nfor i in range(n):\n    m[a[i]] += [i]\nfor i in range(n, 2 * n):\n    m[a[i]] += [i]\nres = 0\nfor i in sorted(m):\n    if s > d:\n        s, d = d, s\n    a, b = m[i]\n    if a > b:\n        a, b = b, a\n    res += abs(s - a) + abs(b - d)\n    s, d = a, b\nprint(res)"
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
