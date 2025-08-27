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
        _SRC = "s=input()\nt=int(input())\n\nans=[]\nn=len(s)\nclue=[0]*n\nfor i in range(n-1):\n    if(s[i]==s[i+1]):\n        clue[i]+=1\nL=[clue[0]]\nfor i in range(1,n):\n    L.append(L[i-1]+clue[i])\n\nfor i in range(t):\n    A,B=input().split()\n    A=int(A)-1\n    B=int(B)-1\n    r=0\n    x=L[B-1]\n    y=L[A-1]\n    if(A-1<0):\n        y=0\n    ans.append(x-y)\n\nfor i in range(t):\n    print(ans[i])\n    \n"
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
