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
        _SRC = "from sys import stdin, stdout\n\n\ndef __starting_point():\n\n    def omkar_and_last_floor(a, n, m):\n\n        dp = [[0 for c in range(m)] for r in range(m)]\n\n        #print(dp)\n        for r in range(m):\n            for l in range(r,-1,-1):\n                for k in range(l, r+1):\n                    cnt = 0\n                    for i in range(n):\n                        if l <= a[i][k][0] and a[i][k][1] <= r:\n                            cnt += 1\n                    lr = cnt*cnt\n                    if k-1 >= l:\n                        lr += dp[l][k-1]\n                    if k+1 <= r:\n                        lr += dp[k + 1][r]\n\n                    dp[l][r] = max(dp[l][r], lr)\n        #print(dp)\n        return dp[0][m-1]\n\n\n    n, m = list(map(int, stdin.readline().split()))\n    a = [[[0,0] for c in range(m)] for r in range(n)]\n    for i in range(n):\n        k = int(stdin.readline())\n        for j in range(k):\n            l, r = list(map(int, stdin.readline().split()))\n            for x in range(l, r+1):\n                a[i][x-1][0] = l-1\n                a[i][x-1][1] = r-1\n\n    print(omkar_and_last_floor(a, n, m))\n\n\n__starting_point()"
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
