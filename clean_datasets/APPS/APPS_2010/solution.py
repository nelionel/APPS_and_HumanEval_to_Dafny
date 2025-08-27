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
        _SRC = "import sys\nn,m=list(map(int,sys.stdin.readline().split()))\n\nL=list(map(int,sys.stdin.readline().split()))\nc=0\nAns=\"\"\nfor i in range(m):\n    x=list(map(int,sys.stdin.readline().split()))\n    if(x[0]==1):\n        L[x[1]-1]=x[2]-c\n    elif(x[0]==2):\n        c+=x[1]\n    else:\n        Ans+=str(L[x[1]-1]+c)+\"\\n\"\nsys.stdout.write(Ans)\n"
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
