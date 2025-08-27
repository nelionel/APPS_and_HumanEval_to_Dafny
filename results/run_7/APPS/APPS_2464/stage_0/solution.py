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
        _SRC = "class UnionFind:\n    def __init__(self, N):\n        self.par = [i for i in range(N)]\n        self.rank = [1 for i in range(N)]\n        self.rank[0] = 0\n    def union(self, x, y):\n        if not self.is_same_set(x, y):\n            par_x = self.find_par(x)\n            par_y = self.find_par(y)\n\n            if self.rank[par_x] > self.rank[par_y]:\n                self.rank[par_x] += self.rank[par_y]\n                self.rank[par_y] = 0\n                self.par[par_y] = par_x\n            else:\n                self.rank[par_y] += self.rank[par_x]\n                self.rank[par_x] = 0\n                self.par[par_x] = par_y\n\n    def find_par(self, x):\n        if self.par[x] == x: return x\n        self.par[x] = self.find_par(self.par[x])\n        return self.par[x]\n\n    def is_same_set(self, x, y):\n        return self.find_par(x) == self.find_par(y)\n\n    def size(self, x):\n        return self.rank[self.find_par(x)]\n# 2 unionfind, para 0 e para 1 formando 2 florestas\n# lista de adj\n# verificar todos os componentes existentes e adicionar na resposta n * (n-1)\n\nn = int(input())\n\nadj = [[] for i in range(n+1)]\n\nuf0 = UnionFind(n+1)\nuf1 = UnionFind(n+1)\n\nfor i in range(n-1):\n    x, y, c = list(map(int, input().split()))\n\n    if c == 0:\n        uf0.union(x, y)\n    else:\n        uf1.union(x, y)\n    adj[x].append(y)\n    adj[y].append(x)\nfor i in range(n+1):\n    uf0.find_par(i)\n    uf1.find_par(i)\n\nresp = 0\n\nfor i in set(uf0.par):\n    resp += uf0.rank[i] * (uf0.rank[i] - 1)\nfor i in set(uf1.par):\n    resp += uf1.rank[i] * (uf1.rank[i] - 1)\n\n# pra cada componente do 0-uf verificar se existe esse vertice na 1-uf e ele for conectado com algu\u00e9m, se sim, multiplicar (n-1)*(m-1) sendo n o componente da 0-uf e m o componente da 1-f e adicionar na resposta\n\nfor i in range(len(uf0.par)):\n    if uf0.rank[uf0.find_par(i)] > 1:\n        if uf1.rank[uf1.find_par(i)] > 1:\n            resp += (uf0.rank[uf0.find_par(i)] - 1) * (uf1.rank[uf1.find_par(i)] - 1)\nprint(resp)\n"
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
