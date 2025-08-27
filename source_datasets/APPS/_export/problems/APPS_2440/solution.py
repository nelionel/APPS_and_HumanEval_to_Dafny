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
        _SRC = "import sys\nreader = (s.rstrip() for s in sys.stdin)\ninput = reader.__next__\n\nfrom collections import deque\n\nclass LCA():\n    def __init__(self, G, root):\n        self.n = len(G)\n        self.dep=[0]*self.n\n        self.par=[[-1]*self.n for i in range(18)]\n\n        def bfs(root):\n            que = deque()\n            que.append((-1,root,0))\n            while que:\n                p,v,d = que.pop()\n                self.dep[v]=d\n                self.par[0][v]=p\n                for to in G[v]:\n                    if to != p:\n                        que.append((v,to,d+1))\n\n        bfs(root)\n\n        for i in range(17):\n            for j in range(self.n):\n                self.par[i+1][j]=self.par[i][self.par[i][j]]\n\n    def lca(self,a,b):\n        if self.dep[a]>self.dep[b]:\n            a,b=b,a\n        for i in range(18):\n            if (self.dep[b]-self.dep[a]) & 1<<i:\n                b=self.par[i][b]\n        if a==b:\n            return a\n        for i in range(18)[::-1]:\n            if self.par[i][a]!=self.par[i][b]:\n                a=self.par[i][a]\n                b=self.par[i][b]\n        return self.par[0][a]\n\n    def dist(self, a,b):\n        lca = self.lca(a,b)\n        return self.dep[a]+self.dep[b]-2*self.dep[lca]\n\nn = int(input())\nG = [[] for i in range(n)]\n\nfor i in range(n-1):\n    a,b = list(map(int, input().split()))\n    a,b = a-1,b-1\n    G[a].append(b)\n    G[b].append(a)\n\nL = LCA(G, 0)\n\nq = int(input())\nfor i in range(q):\n    x,y,a,b,k = list(map(int, input().split()))\n    x,y,a,b = x-1,y-1,a-1,b-1\n\n    ab = L.dist(a,b)\n    base = [ab]\n\n    ax = L.dist(a,x)\n    ay = L.dist(a,y)\n    bx = L.dist(b,x)\n    by = L.dist(b,y)\n\n    base.append(ax+1+by)\n    base.append(ay+1+bx)\n\n    flag = any(ki<=k and (k-ki)%2==0 for ki in base)\n\n    if flag:\n        print(\"YES\")\n    else:\n        print(\"NO\")\n\n"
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
