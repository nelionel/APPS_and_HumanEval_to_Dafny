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
        _SRC = "X,n=list(map(int,input().split()))\n\n\nTaken=[True]*(X+1)\nfor i in range(n):\n    x=list(map(int,input().split()))\n    if(x[0]==1):\n        Taken[x[1]]=False\n        Taken[x[2]]=False\n    else:\n        Taken[x[1]]=False\ncnt=0\nminn=0\nmaxx=0\nans=0\nfor i in range(1,X):\n    if(Taken[i]):\n        cnt+=1\n        maxx+=1\n    else:\n        ans+=cnt//2\n        if(cnt%2!=0):\n            ans+=1\n        cnt=0\nans+=cnt//2\nif(cnt%2!=0):\n    ans+=1\nprint(ans,maxx)\n"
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
