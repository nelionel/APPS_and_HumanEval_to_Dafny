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
        _SRC = "import sys\na,m,n=list(map(int,input().split()))\naux=[0]*(a+1)\ninf=10**15\ndp=[aux.copy() for i in range(n+1)]\nm1=10**12\nm2=10**12\nfor i in range(m):\n    l,r=list(map(int,input().split()))\n    if l<m1:\n        m1=l\n    for j in range(l,r):\n        dp[0][j+1]=inf\ns=[]\nfor i in range(1,n+1):\n    x,w=list(map(int,input().split()))\n    s.append(tuple([x,w]))\n    if x<m2:\n        m2=x\nif m2>m1:\n    print(-1)\n    return\ns.sort()\n\nfor i in range(1,n+1):\n    x=s[i-1][0]\n    w=s[i-1][1]\n    for j in range(x+1):\n        dp[i][j]=dp[i-1][j]\n    for j in range(x+1,a+1):\n        if i!=1:\n            dp[i][j]=min(dp[0][j]+dp[i][j-1],dp[i-1][j],w*(j-x)+dp[i][x])\n        else:\n            dp[i][j]=min(dp[0][j]+dp[i][j-1],w*(j-x)+dp[i][x])\n            \nans=dp[-1][-1]\nif ans>=inf:\n    print(-1)\nelse:\n    print(ans)\n"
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
