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
        _SRC = "import sys\n\nn = int(sys.stdin.readline().strip())\na = list(map(int, sys.stdin.readline().strip().split()))\nM = [[0 for i in range (0, 21)] for j in range (0, 21)]\nF = [0 for i in range (0, 21)]\nfor i in range (0, n):\n    x = int(a[i])\n    for j in range (0, 21):\n        if j != x:\n            M[j][x] = M[j][x] + F[j]\n    F[x] = F[x] + 1\nans = 0\nfor i in range (0, 21):\n    for j in range (0, i):\n        ans = ans + min(M[i][j], M[j][i])\nprint(ans)"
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
