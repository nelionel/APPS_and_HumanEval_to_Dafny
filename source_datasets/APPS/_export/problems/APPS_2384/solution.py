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
        _SRC = "def main():\n    import sys\n    import numpy as np\n    def input(): return sys.stdin.readline().rstrip()\n    n = int(input())\n    a = list(map(int, input().split()))\n    inf = 1e18\n    k = n%2 + 1\n    dp = np.full((n+1, k+2), -inf, dtype=int)\n    dp[0,0] = 0\n    for i in range(n):\n        for j in range(k+1):\n            dp[i+1, j+1] = max(dp[i+1,j+1],dp[i,j])\n            now = dp[i,j]\n            if (i+j)%2 == 0: now += a[i]\n            dp[i+1,j] = max(dp[i+1,j],now)\n    print(dp[n,k])\n\ndef __starting_point():\n    main()\n__starting_point()"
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
