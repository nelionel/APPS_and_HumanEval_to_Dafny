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
        _SRC = "import sys\nn,r,avg=list(map(int,input().split()))\nL=[]\ntot=0\nfor i in range(n):\n    L.append(list(map(int,input().split())))\n    L[i][0],L[i][1]=L[i][1],L[i][0]\n    tot+=L[i][1]\n    L[i][1]=r-L[i][1]\nreq=avg*n\nL.sort()\nind=0\nans=0\nwhile(ind<n and req>tot):\n    diff=req-tot\n    if(L[ind][1]>=diff):\n        ans+=diff*L[ind][0]\n        tot+=diff\n        L[ind][1]-=diff\n    else:\n        ans+=L[ind][1]*L[ind][0]\n        tot+=L[ind][1]\n        L[ind][1]=0\n    ind+=1\nprint(ans)\n"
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
