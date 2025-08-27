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
        _SRC = "import sys\n\nn,m=list(map(int,sys.stdin.readline().split()))\n\n\n\nA=list(map(int,sys.stdin.readline().split()))\n\n\n\nB=list(map(int,sys.stdin.readline().split()))\n\n\n\n\n\nA.sort(reverse=True)\n\nB.sort(reverse=True)\n\na=sum(A)\n\nb=sum(B)\n\nans=0\n\nleft=0\n\nfor i in range(n):\n\n    left+=A[i]\n\n    temp=b*(i+1)+a-left\n\n    if(ans==0):\n\n        ans=temp\n\n    ans=min(ans,temp)\n\n\n\nleft=0\n\nfor i in range(m):\n\n    left+=B[i]\n\n    temp=a*(i+1)+b-left\n\n    if(ans==0):\n\n        ans=temp\n\n    ans=min(ans,temp)\n\nprint(ans)\n\n    \n\n\n\n\n\n# Made By Mostafa_Khaled\n"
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
