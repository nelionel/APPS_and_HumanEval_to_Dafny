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
        _SRC = "n = int(input())\nc, d = {}, {}\nfor x, y in zip(input().split(), input().split()):\n    c[x] = c.get(x, 1) + 1\n    c[y] = c.get(y, 1) + 1\n    if x == y: d[x] = d.get(x, 0) + 2\ns, m = 1, int(input())\nfor k, v in c.items():\n    u = d.get(k, 0)\n    for i in range(v - u, v, 2): s = s * (i * i + i) // 2 % m\n    for i in range(1, v - u): s = s * i % m\nprint(s)"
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
