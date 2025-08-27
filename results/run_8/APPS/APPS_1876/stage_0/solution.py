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
        _SRC = "rr = lambda: input().strip()\nrri = lambda: int(rr())\nrrm = lambda: list(map(int, rr().split()))\nMOD = 10**9 + 7\n\nclass DSU:\n    def __init__(self, N):\n        #R * C is the source, and isn't a grid square\n        self.par = list(range(N+1))\n        self.rnk = [0] * (N+1)\n        self.sz = [1] * (N+1)\n\n    def find(self, x):\n        if self.par[x] != x:\n            self.par[x] = self.find(self.par[x])\n        return self.par[x]\n\n    def union(self, x, y):\n        xr, yr = self.find(x), self.find(y)\n        if xr == yr: return\n        if self.rnk[xr] < self.rnk[yr]:\n            xr, yr = yr, xr\n        if self.rnk[xr] == self.rnk[yr]:\n            self.rnk[xr] += 1\n\n        self.par[yr] = xr\n        self.sz[xr] += self.sz[yr]\n\n    def size(self, x):\n        return self.sz[self.find(x)]\n        \ndef solve(N, K, edges):\n    graph = [[] for _ in range(N)]\n    dsu = DSU(N)\n    for u,v,w in edges:\n        u-=1;v-=1\n        if w==0: #red\n            dsu.union(u, v)\n\n    ans = pow(N, K, MOD)\n    for x in range(N):\n        if dsu.find(x) == x:\n            ans -= pow(dsu.size(x), K, MOD)\n            ans %= MOD\n    return ans\n\nfor tc in range(1):#rri()):\n    N, K = rrm()\n    edges = [rrm() for _ in range(N-1)]\n    print(solve(N, K, edges))\n"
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
