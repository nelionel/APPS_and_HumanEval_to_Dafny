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
        _SRC = "import numpy as np\nINF = 10**15\ndef solve(n, k, h):\n    dp = np.full((n+1, n+1), INF, dtype=int)\n    dp[0, 0] = 0\n    h = np.array([0] + h, dtype=int)\n    for i, h_i in enumerate(h[1:], 1):\n        t = np.maximum(h_i - h[:i], 0)\n        dp[i,1:] = np.min(dp[:i,:-1]+t[:,None], axis=0)\n    return np.min(dp[:, n-k])\n\nn, k = map(int, input().split())\nh = list(map(int, input().split()))\nprint(solve(n, k, h))"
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
