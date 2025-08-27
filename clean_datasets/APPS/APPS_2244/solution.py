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
        _SRC = "import sys\nn,m=list(map(int,sys.stdin.readline().split()))\nP={}\nfor i in range(m):\n    a,b=list(map(int,sys.stdin.readline().split()))\n    P[(a-1,b-1)]=1\n\nA=[-1]*n\nA[0]=0\nfor i in range(1,n):\n    j=1\n    A[i]=i\n    x=i\n    while(x>0 and (A[x-1],A[x]) in P):\n        A[x-1],A[x]=A[x],A[x-1]\n        x-=1\nAnss=\"\"\nfor i in range(n):\n    Anss+=str(A[i]+1)+\" \"\nsys.stdout.write(Anss)\n"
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
