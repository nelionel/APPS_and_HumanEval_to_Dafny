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
        _SRC = "n = int(input())\nf = [int(x) - 1 for x in input().split()]\np = [-1] * n\ng = [0] * n\nh = [0] * n\nm = 0\nfor i in range(n):\n    if f[i] == i:\n        p[i] = m\n        h[m] = i + 1\n        m += 1\n\nh = h[:m]\n\nfor i in range(n):\n    if p[f[i]] == -1:\n        print(-1)\n        return\n    g[i] = p[f[i]] + 1\n\nprint(m)\nprint(\" \".join([str(x) for x in g]))\nprint(\" \".join([str(x) for x in h]))\n\n"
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
