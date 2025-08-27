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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,x=list(map(int,input().split()))\nA=list(map(int,input().split()))\n\nMIN_R=[A[-1]]\nfor a in A[:-1][::-1]:\n    MIN_R.append(min(a,MIN_R[-1]))\n\nMIN_R=MIN_R[::-1]\n\nMAX=x\n\nfor i in range(n-1):\n    if A[i]>MIN_R[i+1]:\n        MAX=min(MAX,A[i])\n\nMAX_L=[A[0]]\nfor a in A[1:]:\n    MAX_L.append(max(a,MAX_L[-1]))\n\nMIN=0\nfor i in range(1,n):\n    if MAX_L[i-1]>A[i]:\n        MIN=max(MIN,A[i])\n\nNEED=[i for i in range(x+3)]\n\nfor i in range(n-1):\n    if A[i]>MIN_R[i+1]:\n        NEED[1]=max(NEED[1],MIN_R[i+1])\n        NEED[MIN_R[i+1]+1]=max(NEED[MIN_R[i+1]+1],A[i])\n\nfor i in range(1,x+2):\n    NEED[i]=max(NEED[i],NEED[i-1])\n\nANS=0\n\nfor i in range(1,MAX+1):\n    ANS+=x-max(MIN,NEED[i])+1\n\n    #print(i,ANS)\n\nprint(ANS)\n"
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
