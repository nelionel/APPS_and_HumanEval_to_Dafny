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
        _SRC = "def f(n,k):\n    s=[]\n    row=[[0 for i in range(n)] for i in range(n)]\n    col=[[0 for i in range(n)] for i in range(n)]\n    flag=0\n    for i in range(n):\n        s.append(list(input().strip()))\n    for i in range(n):\n        for j in range(n):\n            if s[i][j]==\"X\":\n                s[i][j]=1\n            elif s[i][j]==\".\":\n                s[i][j]=0\n                flag=1\n            else:\n                s[i][j]=-1\n            row[i][j]=col[j][i]=s[i][j]\n            \n    for i in range(n):\n        temp=[]\n        for j in range(n-k+1):\n            temp=s[i][j:j+k]\n            if sum(temp)>=k-1:\n                return True\n            temp=col[i][j:j+k]\n            if sum(temp)>=k-1:\n                return True\n    d1=[0 for i in range(n)]\n    d2=[0 for i in range(n)]\n    for i in range(n):\n        d1[i]=s[i][i]\n        d2[i]=s[i][n-i-1]\n    for i in range(n-k+1):\n        if sum(d1[i:i+k])>=k-1 or sum(d2[i:i+k])>=k-1:\n            return True\n    return False\nt=int(input())\nfor i in range(t):\n    n,k=list(map(int,input().split()))\n    if f(n,k):\n        print(\"YES\")\n    else:\n        print(\"NO\")"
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
