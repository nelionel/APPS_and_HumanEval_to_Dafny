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
        _SRC = "#http://codeforces.com/contest/958/problem/C1\n\nN,p=list(map(int,input().split()))\nA=list(map(int,input().split()))\nsum1=A[0]\nsum2=sum(A[1:])\nans=(sum1%p)+(sum2%p)\nfor i in range(1,N-1):\n    sum1+=A[i]\n    sum2-=A[i]\n    ans1=sum1%p\n    ans2=sum2%p\n    ans=max(ans1+ans2,ans)\nprint(ans)"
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
