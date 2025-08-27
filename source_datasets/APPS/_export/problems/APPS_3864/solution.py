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
        _SRC = "N=int(input())\nmod=998244353\ninv4=249561088\nA=[inv4,0,3]\nfor i in range(N):\n    A.append(9*A[-1]-24*A[-2]+16*A[-3])\n    A[-1]%=mod\nA[0]-=inv4\nB=[0 for i in range(N)]\nfor i in range(N):\n    x=i\n    y=N-i-1\n    if x<=y:\n        B[x]=A[i]\n        B[y]=A[i]\n\nP=N*pow(2,N-2+mod-1,mod)\nfor i in range(N):\n    B[i]+=P\n    B[i]%=mod\nQ=pow(2,N-1,mod)\nQinv=pow(Q,mod-2,mod)\nfor i in range(N):\n    B[i]*=Qinv\n    B[i]%=mod\nfor i in range(N):\n    print((B[i]))\n"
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
