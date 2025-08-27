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
        _SRC = "import bisect\n\nn,k=list(map(int,input().split()))\nA=list(map(int,input().split()))\nA.sort()\n\nDP=[[0]*(k+1) for i in range(n)]\n\nfor i in range(n):\n    x=bisect.bisect_right(A,A[i]+5)-1\n    #print(i,x)\n    for j in range(k-1,-1,-1):\n        DP[i][j]=max(DP[i][j],DP[i-1][j])        \n        DP[x][j+1]=max(DP[i-1][j]+x-i+1,DP[x][j+1])\n\nprint(max([DP[i][-1] for i in range(n)]))\n"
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
