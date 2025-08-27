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
        _SRC = "import sys\n\nn = int(input())\nprob = [list(map(float, input().split())) for _ in range(n)]\ndp = [[0.0]*n for _ in range(1 << n)]\ndp[1][0] = 1.0\n\nfor mask in range(3, 1 << n):\n    for i in range(n):\n        if not (mask & (1 << i)):\n            continue\n        for j in range(n):\n            if i != j and mask & (1 << j):\n                dp[mask][i] = max(\n                    dp[mask][i],\n                    dp[mask - (1 << j)][i] * prob[i][j]\n                    + dp[mask - (1 << i)][j] * prob[j][i]\n                )\n\nprint(max(dp[-1]))\n"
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
