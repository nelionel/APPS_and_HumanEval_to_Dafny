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
        _SRC = "from collections import deque\n\nn = int(input())\np = list(map(int,input().split()))\na = list(map(int,input().split()))\nedge = [[] for i in range(n)]\nfor i in range(n-1):\n    edge[p[i]-1].append(i+1)\n\n\ndp = [0 for i in range(n)]\nsize = [not edge[v] for v in range(n)]\n\nres = []\ndeq = deque([0])\nwhile deq:\n    v = deq.popleft()\n    res.append(v)\n    for nv in edge[v]:\n        deq.append(nv)\n\nres = res[::-1]\n\nfor v in res:\n    tmp = -1\n    S = 0\n    for nv in edge[v]:\n        tmp = max(tmp,dp[nv])\n        size[v] += size[nv]\n        S += a[nv]\n\n    if not edge[v]:\n        dp[v] = a[v]\n        continue\n\n    rest = tmp*size[v] - S\n    if a[v]<=rest:\n        dp[v] = tmp\n    else:\n        q = (a[v]-rest)//size[v]\n        r = (a[v]-rest)%size[v]\n        if r:\n            dp[v] = tmp + q + 1\n        else:\n            dp[v] = tmp + q\n    a[v] += S\n\nprint(dp[0])"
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
