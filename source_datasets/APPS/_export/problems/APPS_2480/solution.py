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
        _SRC = "import bisect\nN,K=list(map(int,input().split()))\nA=list(map(int,input().split()))\nS=[0 for i in range(N+1)]\nfor i in range(N):\n    S[i+1]=S[i]+A[i]\n    S[i+1]%=K\nX=[(S[i]-i)%K for i in range(N+1)]\nD=dict()\nfor i in range(N+1):\n    if X[i] in D:\n        D[X[i]].append(i)\n    else:\n        D[X[i]]=[i]\nans=0\nfor k in D:\n    for i in D[k]:\n        L=bisect.bisect_left(D[k],i-K+1)\n        R=bisect.bisect_right(D[k],i+K-1)\n        ans+=R-L-1\nprint((ans//2))\n"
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
