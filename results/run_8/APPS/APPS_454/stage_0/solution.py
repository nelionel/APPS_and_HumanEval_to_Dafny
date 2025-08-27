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
        _SRC = "import numpy as np\n\n\ndef solve(n, k):\n    if k % 2 == 1:\n        return 0\n    k //= 2\n\n    MOD = 10 ** 9 + 7\n\n    dp = np.zeros((1, k + 1), dtype=np.int64)\n    dp[0, 0] = 1\n    for i in range(1, n + 1):\n        max_d = min(i + 1, n - i + 1, k + 1)\n        ndp = np.zeros((max_d, k + 1), dtype=np.int64)\n        for d, ks in enumerate(dp):\n            base = ks[:k - d + 1]\n            if d > 0:\n                ndp[d - 1, d:] += base * d ** 2\n            if max_d > d:\n                ndp[d, d:] += base * (2 * d + 1)\n            if max_d > d + 1:\n                ndp[d + 1, d:] += base\n        dp = ndp % MOD\n\n    return dp[0, k]\n\n\nn, k = list(map(int, input().split()))\nprint((solve(n, k)))\n"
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
