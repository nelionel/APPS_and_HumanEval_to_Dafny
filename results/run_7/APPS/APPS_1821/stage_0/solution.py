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
        _SRC = "import sys\n\ndef solve():\n    n = int(sys.stdin.readline())\n    a = [0] + [int(i) for i in sys.stdin.readline().split()]\n\n    dp = [[0]*(n + 1) for i in range(n + 1)]\n    ans = 0\n\n    maxnum = [0] * (10**5 + 2)\n    maxmod = [0] * 7\n\n    for y in range(n + 1):\n        maxmod = [0] * 7\n\n        for ai in a:\n            maxnum[ai] = 0\n\n        for i in range(y):\n            maxmod[a[i] % 7] = max(maxmod[a[i] % 7], dp[i][y])\n            maxnum[a[i]] = max(maxnum[a[i]], dp[i][y])\n\n        for x in range(y + 1, n + 1):\n            dp[x][y] = max(maxmod[a[x] % 7], maxnum[a[x] + 1], maxnum[a[x] - 1], dp[0][y]) + 1\n            dp[y][x] = dp[x][y]\n            maxmod[a[x] % 7] = max(maxmod[a[x] % 7], dp[x][y])\n            maxnum[a[x]] = max(maxnum[a[x]], dp[x][y])\n            ans = max(ans, dp[x][y])\n\n    print(ans)\n\ndef __starting_point():\n    solve()\n__starting_point()"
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
