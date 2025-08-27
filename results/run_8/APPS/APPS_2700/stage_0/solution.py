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
        _SRC = "T=eval(input())\nfor i in range(T):\n a,b,c,d=list(map(int,input().split()))\n x=c-a\n n1=b-a+1\n n2=d-c+1\n s=0\n if x<=0:\n  t=n2-abs(x)-1\n  for j in range(t,max(0,d-b-1),-1):\n   s=s+j\n if x>0:\n  t=n2\n  for j in range(x,max(0,c-b-1),-1):\n   s=s+t\n  if (c-b)<=0:\n   for j in range(t-1,max(0,d-b-1),-1):\n    s=s+j\n print(s)\n   \n \n   \n"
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
