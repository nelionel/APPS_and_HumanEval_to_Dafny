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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,m=list(map(int,input().split()))\nMAP=[list(input().strip()) for i in range(n)]\n\nfrom collections import deque\nQ=deque()\nQ.append([0,0])\n\nwhile Q:\n    x,y=Q.pop()\n\n    if x+1<n and MAP[x+1][y]==\".\":\n        MAP[x+1][y]=1\n        Q.append([x+1,y])\n\n    if y+1<m and MAP[x][y+1]==\".\":\n        MAP[x][y+1]=1\n        Q.append([x,y+1])\n\nQ.append([n-1,m-1])\n\n\nwhile Q:\n    x,y=Q.pop()\n\n    if x-1>=0 and MAP[x-1][y]==1:\n        MAP[x-1][y]=0\n        Q.append([x-1,y])\n\n    if y-1>=0 and MAP[x][y-1]==1:\n        MAP[x][y-1]=0\n        Q.append([x,y-1])\n\nif MAP[n-1][m-1]!=1:\n    print(0)\n    return\n\nSCORE=[0]*(n+m+5)\n\nfor i in range(n):\n    for j in range(m):\n        if MAP[i][j]==0:\n            SCORE[i+j]+=1\n\nif 1 in SCORE:\n    print(1)\nelse:\n    print(2)\n    \n"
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
