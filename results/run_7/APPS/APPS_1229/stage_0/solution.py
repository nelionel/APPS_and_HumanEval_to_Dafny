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
        _SRC = "from sys import stdin\nn,m=list(map(int,stdin.readline().strip().split()))\ns=[]\nfor i in range(n):\n    s.append(list(map(ord,list(stdin.readline().strip()))))\n    for j in range(m):\n        s[-1][j]=s[-1][j]-97\nct=[tuple(map(int,stdin.readline().strip().split())) for i in range(n)]\nmc=[[0 for i in range(22)] for j in range(22)]\nc=[[0 for i in range(22)] for i in  range(22)]\nmaxmask=1<<n\nmaxx=10**8\ndp=[maxx for i in range(maxmask)]\nfor i in range(n):\n    for j in range(m):\n        mx=0\n        for k in range(n):\n            if s[i][j]==s[k][j]:\n                mc[i][j]|=(1<<k)\n                c[i][j]+=ct[k][j]\n                mx=max(mx,ct[k][j])\n        c[i][j]-=mx\ndp[0]=0\nfor i in range(1,maxmask):\n    for j in range(n):\n        if i & (1<<j):\n            lb=j\n            break\n    mask=i\n    for j in range(m):\n        dp[mask]=min(dp[mask],dp[mask ^(1<<lb)]+ct[lb][j],dp[mask & (mask ^ mc[lb][j])]+c[lb][j])\nprint(dp[(1<<n)-1])\n        \n            \n            \n            \n    \n\n    \n\n\n    \n"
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
