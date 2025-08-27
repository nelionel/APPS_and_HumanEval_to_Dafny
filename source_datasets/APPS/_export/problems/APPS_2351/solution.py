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
        _SRC = "def vasya_and_array():\n    n,k,leng = [int(x) for x in input().split()]\n    if(leng==1):\n        return 0\n    a = [int(x) for x in input().split()]\n    mod = 998244353\n    a.insert(0,0)\n    dp = [[0 for x in range((k+1))] for y in range(n+1)]\n    sumdp = [0 for _ in range(n+1)]\n    sumdp[0]=1\n    count = [0 for _ in range(k+1)]\n    \n    for i in range(1,n+1):\n        for j in range(1,k+1):\n            if(a[i]==-1 or a[i]==j):\n                dp[i][j] = sumdp[i-1]\n                count[j]+=1\n                if(count[j] >= leng):\n                    dp[i][j]-=(sumdp[i-leng] - dp[i-leng][j])\n                dp[i][j]%=mod\n                sumdp[i]+=dp[i][j]\n                sumdp[i]%=mod\n            else:\n                count[j]=0\n        \n    return (sumdp[n])\n    \nprint(vasya_and_array()) "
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
