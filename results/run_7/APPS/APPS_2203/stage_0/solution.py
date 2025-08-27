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
        _SRC = "from collections import *\nh,q=list(map(int,input().split()))\nd=defaultdict(lambda:0)\nd[2**h]=0\nd[2**(h-1)]=0\nfor _ in range(q):\n\ti,l,r,a=list(map(int,input().split()))\n\tl,r=l*2**(h-i),(r+1)*2**(h-i)\n\tif a:d[1]+=1;d[l]-=1;d[r]+=1\n\telse:d[l]+=1;d[r]-=1\ns=0\nl=0\nD=sorted(d.items())\nfor (a,x),(b,_) in zip(D,D[1:]):\n\ts+=x\n\tif s==0:q=a;l+=b-a\nprint((\"Game cheated!\",q,\"Data not sufficient!\")[min(l,2)])\n"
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
