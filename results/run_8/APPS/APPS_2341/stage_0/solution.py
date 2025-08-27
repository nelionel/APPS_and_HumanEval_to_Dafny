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
        _SRC = "n,m=map(int,input().split())\nL=[]\nfor i in ' '*n:L.append(input())\ndp=[[0]*m for i in range(n)]\nfor i in range(n+m-1):\n    rightmin=max(0,i-(n-1))\n    leftmin=max(0,i-(m-1))\n    left=i-rightmin\n    jstart = max(0, i - (n - 1))\n    for j in range(abs(left-leftmin)+1):\n        jj=jstart+j\n        ii=i-jj\n        if jj<2 or ii<1 or ii==n-1:\n            dp[ii][jj]=1\n            continue\n        if L[ii+1][jj-1]==L[ii][jj-1]==L[ii][jj-2]==L[ii-1][jj-1]==L[ii][jj]:\n            dp[ii][jj]=min(dp[ii+1][jj-1],dp[ii][jj-1],dp[ii][jj-2],dp[ii-1][jj-1])+1\n        else:dp[ii][jj]=1\nct=0\nfor i in dp:\n    for j in i:\n        ct+=j\nprint(ct)"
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
