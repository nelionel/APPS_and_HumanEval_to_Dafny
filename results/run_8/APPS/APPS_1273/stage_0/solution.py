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
        _SRC = "INT = lambda: int(input())\nINTM = lambda: map(int,input().split())\nSTRM = lambda: map(str,input().split())\nSTR = lambda: str(input())\nLIST = lambda: list(map(int,input().split()))\nLISTS = lambda: list(map(str,input().split()))\nfrom collections import deque\n\nclass Graph():\n    def __init__(self, v):\n        from heapq import heappop, heappush\n        self.v = v\n        self.graph = [[] for _ in range(v)]\n        self.INF = 10 ** 9\n    \n    def addEdge(self, start, end, edge):\n        self.graph[start].append((end, edge))\n        self.graph[end].append((start, edge))\n\ndef do():\n    n=INT()\n    g=Graph(n)\n    for i in range(n-1):\n        a,b=INTM()\n        a-=1\n        b-=1\n        g.addEdge(a,b,i)\n\n    \n    que=deque()\n    check=[True]*n\n    clrs=[0]*(n-1)\n    que.append([0,0])\n    check[0]=False\n    while que:\n        clr=1\n        now,clr_f=que.popleft()\n        if clr_f==1:\n            clr=2\n        for next,i in g.graph[now]:\n            if check[next]:\n                check[next]=False\n                que.append([next,clr])\n                clrs[i]=clr\n                clr+=1\n                if clr==clr_f:\n                    clr+=1\n    \n    print(max(clrs))\n    for i in range(n-1):\n        print(clrs[i])\n\n\n\n\n\n\n\n\ndef __starting_point():\n    do()\n__starting_point()"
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
