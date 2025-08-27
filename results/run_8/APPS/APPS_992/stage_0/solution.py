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
        _SRC = "import numpy as np\nn,s=map(int,input().split())\na=list(map(int,input().split()))\nmod=998244353\ndp=np.zeros([n+1,s+1],int)\ndp[0][0]=1\nfor i in range(1,n+1):\n  dp[i][:]=dp[i-1][:]*2\n  dp[i][a[i-1]:]+=dp[i-1][:-a[i-1]]\n  dp[i][:]%=mod\nprint(dp[n][s])"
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
