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
        _SRC = "def Intersect(aa,bb,xx,yy):\n    a=min(aa,bb)\n    b=max(aa,bb)\n    x=min(xx,yy)\n    y=max(xx,yy)\n    \n    if(a>=x and b<=y):\n        return False\n    if(x>=a and y<=b):\n        return False\n    if(b<=x):\n        return False\n    if(y<=a):\n        return False\n    return True\n\nN=int(input())\n\ncase=False\n\nL=list(map(int,input().split()))\n\nfor i in range(N-1):\n    for j in range(i+1,N-1):\n        if(Intersect(L[i],L[i+1],L[j],L[j+1])):\n            case=True\nif(case):\n    print(\"yes\")\n\nelse:\n    print(\"no\")\n"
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
