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
        _SRC = "import sys\ninput = lambda: sys.stdin.readline().rstrip()\n\nN, M = list(map(int, input().split()))\nX = []\nfor _ in range(N):\n    a, b = list(map(int, input().split()))\n    X.append((a, b))\nY = []\nfor _ in range(M):\n    c, d = list(map(int, input().split()))\n    c, d = c, d+1\n    Y.append((c, d))\nY.sort(key = lambda x: -x[0])\n\nZ = [0] * 1001001\nfor a, b in X:\n    for c, d in Y:\n        if c >= a:\n            Z[c-a] = max(Z[c-a], d - b)\n\nans = 1 << 30\nma = 0\nfor i in range(1001000)[::-1]:\n    ma = max(ma, Z[i])\n    ans = min(ans, ma + i)\nprint(ans)\n\n"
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
