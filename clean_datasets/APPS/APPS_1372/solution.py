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
        _SRC = "import numpy as np\n\n\ndef solve(H, A, B):\n    A_max = A.max()\n    dp = np.zeros(H + A_max + 1, dtype=np.int64)\n    for i in range(A_max + 1, H + A_max + 1):\n        dp[i] = np.min(dp[i - A] + B)\n    return dp[-1]\n\n\nH, N, *AB = list(map(int, open(0).read().split()))\nA = np.array(AB[::2], dtype=np.int64)\nB = np.array(AB[1::2], dtype=np.int64)\nprint((solve(H, A, B)))\n"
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
