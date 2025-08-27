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
        _SRC = "def main():\n    N, M = map(int, input().split())\n    A = set(map(int, input().split()))\n\n\n    cost = [-1, 2, 5, 5, 4, 5, 6, 3, 7, 6]\n    B = []\n    for i in range(1, 10):\n        if i in A:\n            B.append((cost[i], i))\n\n    B = B[::-1]\n    dp = [[-1, -1] for i in range(N+1)]\n    dp[0][0] = 0\n    for i in range(1, N+1):\n        for x, y in B:\n            if i >= x and dp[i-x][0] >= 0:\n                if dp[i][0] < dp[i-x][0] + 1:\n                    dp[i][0] = dp[i-x][0] + 1\n                    dp[i][1] = y\n    id = N\n    ans = []\n    # print(dp)\n    while(id > 0):\n        ans.append(dp[id][1])\n        id -= cost[dp[id][1]]\n    ans.sort(reverse=True)\n    print(\"\".join(map(str, ans)))\nmain()"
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
