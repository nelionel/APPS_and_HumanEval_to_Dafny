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
        _SRC = "import math\nw,m,k=list(map(int,input().split()))\n\nx=int(\"1\"+(\"0\"*len(str(m))))\n\nh=x-m\nn=len(str(m))\n\nans=w//(n*k)\n\nif(ans>h):\n    ans=h\n    w-=h*n*k\n    while(w>0):\n        n+=1\n        x=w//(n*k)\n        if(x>=10**(n-1)*9):\n            ans+=(10**(n-1))*(9)\n            w-=(n*k*(10**(n-1))*(9))\n        else:\n            ans+=x\n            break\nprint(ans)\n    \n    \n"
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
