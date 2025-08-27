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
        _SRC = "n=int(input())\na=tuple(map(int,input().split()))\nc={}\np={}\ns=x=y=0\nm=-1e18\nfor i in range(0,len(a)):\n    d=c.get(a[i])\n    if d!=None and s-d+a[i]*2>m:\n        m=s-d+a[i]*2\n        x,y=p.get(a[i]),i\n    if(a[i]>0):s+=a[i]  \n    if p.get(a[i])==None:\n        p[a[i]]=i\n        c[a[i]]=s\na=[str(i+1) for i in range(0,len(a)) if i!=x and i!=y and (a[i]<0 or i<x or i>y)]\nprint(m,len(a))\nprint(\" \".join(a))\n"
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
