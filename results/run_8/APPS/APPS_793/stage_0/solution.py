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
        _SRC = "import numpy as np\nN, M = map(int, input().split())\nMOD = 10**9+7\ns = np.array([int(c) for c in input().split()], dtype=np.int32)\nt = np.array([int(c) for c in input().split()], dtype=np.int32)\ndp = np.zeros((N+1,M+1), np.int64)\ndp[0] = 1\nfor i in range(N):\n  mask = s[i]==t\n  dp[i+1,1:][mask] = dp[i,:-1][mask]\n  dp[i+1] = (np.cumsum(dp[i+1])+dp[i])%MOD\nprint(dp[-1,-1])"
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
