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
        _SRC = "def check(l, r, a, b):\n    if a < 0 or b >= 2 * N:\n        return 0\n    def val(p):\n        if p in [a, b]: return '0'\n        if l <= p and p < r: return '1'\n        return '-1'\n    for i in range(K):\n        x, y = val(A[i]), val(C[i])\n        if A[i] in [a, b] or C[i] in [a, b]:\n            if not eval(x + B[i] + y):\n                return 0\n    return 1\n\nN, K = list(map(int, input().split()))\ntmp = [input().split() for i in range(K)]\ntry: A, B, C = list(zip(*tmp))\nexcept: A, B, C = [], [], []\nA = [int(x) - 1 for x in A]\nB = ['==' if x is '=' else x for x in B]\nC = [int(x) - 1 for x in C]\n\ndp = []\nfor i in range(N + 1):\n    dp.append([0] * (2 * N + 1))\n\ndp[N][0] = 1\nfor i in range(N, 0, -1):\n    for j in range(0, 2 * (N - i) + 3):\n        d, k = 0, j + 2 * i - 2\n        if check(j, k, j - 2, j - 1): d += dp[i][j - 2]\n        if check(j, k, j - 1, k): d += dp[i][j - 1]\n        if check(j, k, k, k + 1): d += dp[i][j]\n        dp[i - 1][j] = d\n\nprint(sum(dp[0]) // 3)\n"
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
