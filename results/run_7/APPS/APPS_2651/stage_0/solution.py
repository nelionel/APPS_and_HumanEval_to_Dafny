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
        _SRC = "x,y=map(int, input().split())\nA=list(map(int, input().split()))\nB=list(map(int, input().split()))\nA,B=sorted(A)[::-1],sorted(B)[::-1]\nmod=10**9+7\nX,Y=0,0\nfor i in range(x):\n  d=A[i]*(x-i)-A[i]*(i)-A[i]\n  X+=d\n  X%=mod\nfor i in range(y):\n  d=B[i]*(y-i)-B[i]*(i)-B[i]\n  Y+=d\n  Y%=mod\nprint(X*Y%mod)"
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
