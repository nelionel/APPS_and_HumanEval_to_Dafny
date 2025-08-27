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
        _SRC = "def bfs(source):\n    q = [0] * (n + 1);\n    fa = [-1] * n\n    l, r = [1] * 2\n    fa[source] = source\n    q[1] = source\n    while l <= r:\n        x = q[l]\n        l += 1\n        for y in e[x]:\n            if  fa[y] == -1:\n                fa[y] = x\n                r += 1\n                q[r] = y\n    i = r;\n    while i >= 1:\n        x = q[i]\n        for y in e[x]:\n            if fa[y] == x:\n                sum[x] += sum[y]\n                dp[x] += dp[y] + min(sum[y], m - sum[y])\n        i -= 1\n\nn, m =[int(x) for x in input().split()]\nm <<= 1\nt = [int(x) for x in input().split()]\ne = [list() for i in range(n)]\nsum = [0] * n\ndp = [0] * n\n#print(len(e), e)\nfor i in range(n - 1):\n    x, y = [int(a) for a in input().split()]\n    e[x - 1].append(y - 1)\n    e[y - 1].append(x - 1)\nfor x in t:\n    sum[x - 1] = 1\nbfs(0)\nprint(dp[0])"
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
