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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn=int(input())\nF=list(map(int,input().split()))\n\nUSE=[0]*(n+1)\n\nB=[]\nfor i in range(n):\n    USE[F[i]]=1\n    if F[i]==0:\n        B.append(i+1)\n\nA=[]\nfor i in range(1,n+1):\n    if USE[i]==0:\n        A.append(i)\n        \nfor i in range(len(A)-1):\n    if A[i]==B[i]:\n        A[i],A[i+1]=A[i+1],A[i]\n\nif A[-1]==B[-1]:\n    A[-1],A[-2]=A[-2],A[-1]\n\nind=0\n\nfor i in range(n):\n    if F[i]==0:\n        F[i]=A[ind]\n        ind+=1\n\nprint(*F)\n"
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
