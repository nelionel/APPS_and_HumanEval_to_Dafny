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
        _SRC = "n,q=list(map(int,input().split()))\n\nA=list(map(int,input().split()))\n\n\nC=[0]*n\n\nfor i in range(q):\n    l,r=list(map(int,input().split()))\n    C[l-1]+=1\n    if(r!=n):\n        C[r]-=1\n\n\nfor i in range(1,n):\n    C[i]+=C[i-1]\n\nC.sort()\nA.sort()\n\nans=0\nfor i in range(n):\n    ans+=C[i]*A[i]\nprint(int(ans))\n"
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
