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
        _SRC = "n = int(input())\nt = [tuple(map(int, input().split())) for i in range(n)]\n\nm = max(t)\nd = 2 * m[0] + len(bin(m[1])) - 1\n\nt = sorted([i for i in t if 2 * i[0] + len(bin(i[1])) > d])\np, k = t[0][0], t[0][1] - 1\n\nfor i in range(1, len(t)):\n    p, k = t[i][0], max(t[i][1] - 1, k >> 2 * (t[i][0] - p))\n\nprint(p + (len(bin(k)) + 1) // 2 - 1)"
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
