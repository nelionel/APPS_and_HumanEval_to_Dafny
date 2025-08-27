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
        _SRC = "def f(x):\n    z=[0 for i in range(len(x))]\n    l=0\n    r=0\n    for i in range(1,len(x)):\n        if i<=r:\n            z[i]=min(z[i-l],r-i+1)\n        while i+z[i]<len(x) and x[z[i]]==x[i+z[i]]:\n            z[i]+=1\n        if i+z[i]-1>r:\n            l,r=i,i+z[i]-1\n    return z\na=list(map(int,input('').split()))\nn,a,b=a[0],a[1],a[2]\ns=input('')\ndp=[0 for i in range(n)]\ndp[0]=a\nfor i in range(1,n):\n    t=s[:i+1]\n    dp[i]=dp[i-1]+a\n    q=f(t[::-1])\n    maxs=[0 for j in range(i+1)]\n    maxs[0]=q[i]\n    for j in range(1,i):\n        maxs[j]=max(maxs[j-1],q[i-j])\n    for j in range(i):\n        if maxs[j]>=i-j:\n            dp[i]=min(dp[i],dp[j]+b)\nprint(dp[len(dp)-1])\n            \n"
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
