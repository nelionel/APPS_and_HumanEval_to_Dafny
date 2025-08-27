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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn,k=list(map(int,input().split()))\nR=[list(map(int,input().split())) for i in range(n-1)]\n\nRDICT={tuple(sorted([R[i][0],R[i][1]])):i for i in range(n-1)}\n\nC=[[] for i in range(n+1)]\n\nfor x,y in R:\n    C[x].append(y)\n    C[y].append(x)\n\nCLEN=[]\nfor i in range(1,n+1):\n    CLEN.append(len(C[i]))\n    \nfrom collections import Counter\ncounter=Counter(CLEN)\n\nCV=sorted(list(counter.keys()),reverse=True)\n\ncvsum=0\ncities=1\n\nfor cv in CV:\n    cvsum+=counter[cv]\n    if cvsum>k:\n        cities=cv\n        break\n\nprint(cities)\nANS=[0]*(n-1)\n\nfrom collections import deque\nQUE = deque()\nQUE.append([1,1])\nVISITED=[0]*(n+1)\n\nwhile QUE:\n    city,roadnum=QUE.pop()\n    VISITED[city]=1\n\n    for to in C[city]:\n        if VISITED[to]==0:\n            ANS[RDICT[tuple(sorted([city,to]))]]=roadnum\n            roadnum=roadnum%cities+1\n            QUE.append([to,roadnum])\n\nprint(*ANS)\n        \n    \n\n"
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
