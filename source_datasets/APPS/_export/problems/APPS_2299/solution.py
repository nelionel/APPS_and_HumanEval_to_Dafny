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
        _SRC = "n, m = list(map(int, input().split()))\nM = [list(map(int, input().split())) for r in range(n)]\n\ndepth = [[1] * m for r in range(n)]\n\nfor c in range(m):\n    for r in range(1, n):\n        if M[r][c] >= M[r - 1][c]:\n            depth[r][c] = depth[r - 1][c] + 1\n\nmax_depth = [max(col) for col in depth]\n\nans = \"\"\nk = int(input())\nfor i in range(k):\n    l, r = list(map(int, input().split()))\n    if max_depth[r - 1] >= r - l + 1:\n        ans += \"Yes\\n\"\n    else:\n        ans += \"No\\n\"\n\nprint(ans)\n"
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
