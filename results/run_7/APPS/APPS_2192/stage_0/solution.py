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
        _SRC = "n = int(input())\np = [list(map(int, input().split())) for i in range(n)]\nt = [[0] * n for i in range(n)]\nfor i in range(n):\n    t[i][i], p[i][i] = p[i][i], 0\n    for j in range(i + 1, n):\n        t[j][i] = t[i][j] = d = (p[i][j] + p[j][i]) / 2\n        p[i][j] -= d\n        p[j][i] -= d\nfor i in t: print(' '.join(map(str, i)))\nfor i in p: print(' '.join(map(str, i)))\n\n"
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
