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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nN,M=map(int,input().split())\nA=list(map(int,input().split()))\nB=list(map(int,input().split()))\n\n# node : 0<=i<=3*N-1, i:minus i+1: delete i+2: plus\n# start : 3*N\n# goal : 3*N+1\n\nEDGE=[dict() for i in range(3*N+2)]\nV=3*N+2\nstart=3*N\ngoal=3*N+1\n\nfor i in range(N):\n    EDGE[start][3*i] = -B[i] + (1<<30)\n    EDGE[3*i][3*i+1] = A[i] + (1<<30)\n    EDGE[3*i+1][3*i+2] = B[i] + (1<<30)\n    EDGE[3*i+2][goal] = float(\"inf\")\n\nfor i in range(M):\n    x,y=map(int,input().split())\n    x-=1\n    y-=1\n\n    EDGE[3*x+1][3*y] = float(\"inf\")\n    EDGE[3*y+1][3*x] = float(\"inf\")\n\nANS=0\nwhile True:\n    USED=[0]*V\n    ROUTE=[-1]*V\n    Q=[(start,float(\"inf\"))]\n    \n    while Q: # DFS\n        NOW,cost=Q.pop()\n        if NOW==goal:\n            break\n\n        for to in EDGE[NOW]:\n            if USED[to]==0 and EDGE[NOW][to]!=0: \n                ROUTE[to]=NOW\n                USED[to]=1\n                Q.append((to,min(cost,EDGE[NOW][to])))\n    else:\n        break\n    \n    ANS+=cost\n    i=goal\n    while i!=start: # goal\u304b\u3089\u305f\u3069\u308a,Route\u3092\u4f7f\u3063\u3066EDGE\u306e\u66f4\u65b0\n        j=ROUTE[i]\n        EDGE[j][i]-=cost # \u4f7f\u3063\u305f\u30eb\u30fc\u30c8\u3092\u3044\u3051\u306a\u304f\u66f4\u65b0\n        if j in EDGE[i]:\n            EDGE[i][j]+=cost # \u9006\u5411\u304d\u306b\u9032\u3081\u308b\u3088\u3046\u306b\u3059\u308b.\u3053\u308c\u3089\u3092\u91cd\u307f\u3064\u304d\u306b\u3059\u308c\u666e\u901a\u306e\u30d5\u30ed\u30fc\n        else:\n            EDGE[i][j]=cost\n            \n        i=j\n        \nprint(-(ANS-(N<<30)))"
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
