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
        _SRC = "n,m,i,j,a,b=list(map(int,input().split()))\n\nans=100000000000\n\nif((i,j)==(n,1) or (i,j)==(1,1) or (i,j)==(1,m) or (i,j)==(n,m)):\n    print(0)\n\nelse:\n    #Corner (1,1)\n\n    hor=i-1\n    ver=j-1\n\n    if(hor%a==0 and ver%b==0):\n        x=hor//a\n        y=ver//b\n        if(x%2==y%2 and a<=n-1 and b<=m-1):\n            ans=min(ans,max(x,y))\n\n    #Corner (n,m)\n\n    hor=abs(i-n)\n    ver=abs(j-m)\n\n    if(hor%a==0 and ver%b==0):\n        x=hor//a\n        y=ver//b\n        if(x%2==y%2 and a<=n-1 and b<=m-1):\n            ans=min(ans,max(x,y))\n\n    #Corner (1,m)\n\n    hor=i-1\n    ver=abs(j-m)\n\n    if(hor%a==0 and ver%b==0):\n        x=hor//a\n        y=ver//b\n        if(x%2==y%2 and a<=n-1 and b<=m-1):\n            ans=min(ans,max(x,y))\n\n    #Corner (n,1)\n\n    hor=abs(n-i)\n    ver=j-1\n\n    if(hor%a==0 and ver%b==0):\n        x=hor//a\n        y=ver//b\n        if(x%2==y%2 and a<=n-1 and b<=m-1):\n            ans=min(ans,max(x,y))\n    if(ans!=100000000000):\n        print(ans)\n    else:\n        print(\"Poor Inna and pony!\")\n        \n"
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
