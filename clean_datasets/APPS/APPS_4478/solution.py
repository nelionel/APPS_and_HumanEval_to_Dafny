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
        _SRC = "import sys\nk=int(input())\nL=[]\ndic=dict()\nflag=False\nfor i in range(k):\n    L.append([int(input())])\n    L[i].append(list(map(int,input().split())))\n    s=sum(L[i][1])\n    q=[]\n    for j in range(L[i][0]):\n        if flag:\n            return\n        t=s-L[i][1][j]\n        if t in dic:\n            x,y=dic[t]\n            print(\"YES\")\n            print(i+1,j+1)\n            print(x,y)\n            flag=True\n        else:\n            q.append((t,i+1,j+1))\n    for a,b,c in q:\n        dic[a]=(b,c)\nprint(\"NO\")\n"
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
