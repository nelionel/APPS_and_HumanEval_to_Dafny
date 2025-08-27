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
        _SRC = "n=int(input())\n\nL=[]\nfor i in range(n):\n    L.append(input())\nvalid=True\nx=0\ny=0\nE=[]\np=L[0][0]\nwhile(x<n and y<n):\n    if(L[x][y]!=p):\n        valid=False\n    x+=1\n    y+=1\n    \nx=0\ny=n-1\n\nwhile(x<n and y>=0):\n    if(L[x][y]!=p):\n        valid=False\n    x+=1\n    y-=1\nK={}\nfor i in range(n):\n    for j in range(n):\n        if(L[i][j] in K):\n            K[L[i][j]]+=1\n        else:\n            K[L[i][j]]=1\n\n\nif(not valid or K[p]!=2*n-1 or len(K)!=2):\n    print(\"NO\")\n\nelse:\n    print(\"YES\")\n"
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
