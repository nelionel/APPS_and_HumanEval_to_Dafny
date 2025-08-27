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
        _SRC = "n=int(input())\n\nL=list(map(int,input().split()))\n\nT=int(input())\n\nX=[0]*1005\n\nfor i in range(len(L)):\n    X[L[i]]+=1\n\nfor i in range(1,1005):\n    X[i]+=X[i-1]\nbest=0\nfor i in range(1+T,1005):\n    if(X[i]-X[i-T-1]>best):\n        best=X[i]-X[i-T-1]\nprint(best)\n"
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
