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
        _SRC = "import numpy as np\nfrom sys import stdin\n\n'''\nReference: https://codeforces.com/blog/entry/75046#comment-591494 (1-based index)\n\n(0-based index)\n\nFor a sequence A[l]..A[k]..A[r] with sum S contributes l * (N - r) to answer.\n    0, 1, 2, ..., l....k....r, ..., N - 2, N - 1\n    x  x  x   x   x         v   v     v      v\nThere are l `x` and (N - r) `v`.\n\nEnumerate all possible sequence is impossible. \nConsider all sequeuces with sum S and **ends** at specific r:\n    A[l1]...A[r] -> l1 * (N - r)\n    A[l2]...A[r] -> l2 * (N - r)\n    A[l3]...A[r] -> l3 * (N - r)\n    .\n    .\n    .\nwhich contributes (l1 + l2 + ... + lm) * (N - r) in total.\n\nWe can find *sum of left index for all valid sequence* for each r using DP.\n\n    dp[i][s] = the sum of left index for all sequence that\n                    1. ends at i\n                    2. has sum s\n    \n    dp[i][:A[i]] = 0  since any sequence ends at i has sum >= A[i]\n\n    dp[i][A[i]] = i + 1\n    dp[i][s] = sum(dp[j][s - A[i]] for j in range(i))\n\n    Take A = [2, 3, 4] for example, sequences that end at A[2] are:\n    \n                   [4] -> dp[2][4] = 3\n             [2,    4] \u2198\n                [3, 4] -> dp[2][s] = dp[2][s - 4] for all s\n             [2, 3, 4] \u2197\n    \n    The answer is sum(dp[r][S] * (N - r) for r in range(N))\n\nSo the naive implementation is:\n\n    dp = np.zeros((N, max(S, A.max()) + 1), dtype=np.int64)\n    for i, a in enumerate(A):\n        dp[i, a] = i + 1\n        for s in range(a + 1, S + 1):\n            dp[i, s] = dp[:i, s - a].sum() % M  # here can be optimized\n    \n    ans = 0\n    for i in range(N):\n        ans += (N - i) * dp[i, S]\n        ans = ans % M\n\nhas time O(N * S * N) which results in TLE.\n\nUsing another array to store the cumsum (prefix sum) of dp solves the problem:\n'''\n\nN, S = list(map(int, input().split()))\nA = np.int32(input().split())\nM = 998244353\nV = max(A.max(), S)\n\nans = 0\ndp = np.zeros((N, V + 1), dtype=np.int64)\ncs = np.zeros(V + 1, dtype=np.int64)\nfor i, a in enumerate(A):\n    dp[i, a] = i + 1\n    dp[i, a + 1 : S + 1] = cs[np.arange(a + 1, S + 1) - a]\n    cs = (cs + dp[i]) % M\n    ans = (ans + (N - i) * dp[i, S]) % M\nprint(ans)\n"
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
