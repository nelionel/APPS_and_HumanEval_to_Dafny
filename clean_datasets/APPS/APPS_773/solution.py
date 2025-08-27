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
        _SRC = "from collections import deque\nfrom heapq import heappop, heappush\n \nclass Edge(object):\n    __slots__ = ('x', 'y', 'cap', 'cost', 'inv')\n    def __repr__(self):\n        return f'{self.x}-->{self.y} ({self.cap} , {self.cost})'\n\n\nclass MCFP():\n    def __init__(self):\n        self.G = []\n    \n    def add(self, x, y, cap, cost):\n        G = self.G\n        G.extend(([] for i in range(max(0,max(x,y)+1-len(G)))))\n        e = Edge()\n        e.x=x ; e.y=y; e.cap=cap; e.cost=cost\n        z = Edge()\n        z.x=y ; z.y=x; z.cap=0; z.cost=-cost\n        e.inv=z ; z.inv=e\n        G[x].append(e)\n        G[y].append(z)\n \n    def solve(self, src, tgt, inf=float('inf')):\n        n, G = len(self.G), self.G\n        flowVal = flowCost = 0\n        phi = [0]*n\n        prev = [None]*n\n        inQ = [0]*n\n        cntQ = 1\n        dist = [inf]*n\n        while 1:\n            self.shortest(src, phi, prev, inQ, dist, inf, cntQ)\n            if prev[tgt] == None:\n                break\n            z = inf\n            x = tgt\n            while x!=src:\n                e = prev[x]\n                z = min(z, e.cap)\n                x = e.x\n            x = tgt\n            while x!=src:\n                e = prev[x]\n                e.cap -= z\n                e.inv.cap += z\n                x = e.x\n            flowVal += z\n            flowCost += z * (dist[tgt] - phi[src] + phi[tgt])\n            for i in range(n):\n                if prev[i] != None:\n                    phi[i] += dist[i]\n                    dist[i] = inf\n            cntQ += 1\n            prev[tgt] = None\n        return flowVal, flowCost\n\n    def shortest(self, src, phi, prev, inQ, dist, inf, cntQ):\n        n, G = len(self.G), self.G\n        Q = [(dist[src],src)]\n        inQ[src] = cntQ\n        dist[src] = 0\n        while Q:\n            _, x = heappop(Q)\n            inQ[x] = 0\n            dx = dist[x]+phi[x]\n            for e in G[x]:\n                y = e.y\n                dy = dx + e.cost - phi[y]\n                if e.cap > 0 and dy < dist[y]:\n                    dist[y] = dy\n                    prev[y] = e\n                    if inQ[y] != cntQ:\n                        inQ[y] = cntQ\n                        heappush(Q, (dy, y))\n        return dist, prev\n \n    def __repr__(self):\n        n, G = len(self.G), self.G\n        s = []\n        for i in range(n):\n            s.append('    G[{}]:'.format(i))\n            s.append('\\n'.join('        {}'.format(e) for e in G[i]))\n        return '\\n'.join(s)\n\nimport sys\nints = (int(x) for x in sys.stdin.read().split())\nsys.setrecursionlimit(3000)\n\ndef main():\n    n, q = (next(ints) for i in range(2))\n    leq = [n-1]*n\n    geq = [0]*n\n    for q in range(q):\n        t,l,r,v = (next(ints) for i in range(4))\n        for i in range(l-1, r):\n            if t==1: geq[i] = max(geq[i], v-1)\n            if t==2: leq[i] = min(leq[i], v-1)\n    imp = any(geq[i]>leq[i] for i in range(n))\n    if imp:\n        ans = -1\n    else:\n        src = 2*n+n*n\n        tgt = 2*n+n*n+1\n        G = MCFP()\n        for i in range(n):\n            G.add(src, i, 1, 0)\n        for i in range(n):\n            for j in range(geq[i], leq[i]+1):\n                G.add(i, j+n, 1, 0)\n        for i in range(n):\n            for j in range(n):\n                G.add(i+n, 2*n+i*n+j, 1, 0)\n                G.add(2*n+i*n+j, tgt, 1, 2*j+1)\n        _, ans = G.solve(src, tgt)\n        #print(G)\n        #print(leq, geq)\n    print(ans)\n    return\n\nmain()\n"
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
