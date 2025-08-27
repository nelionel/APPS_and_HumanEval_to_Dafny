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
        _SRC = "import bisect,collections,copy,heapq,itertools,math,numpy as np,string,sys\ndef I(): return int(sys.stdin.readline().rstrip())\ndef LI(): return list(map(int,sys.stdin.readline().rstrip().split()))\ndef S(): return sys.stdin.readline().rstrip()\ndef LS(): return list(sys.stdin.readline().rstrip().split())\n\nclass UnionFind():\n    def __init__(self, n):\n        self.n = n\n        self.parents = [-1] * n\n    def find(self, x):\n        if self.parents[x] < 0:\n            return x\n        else:\n            self.parents[x] = self.find(self.parents[x])\n            return self.parents[x]\n    def union(self, x, y):\n        x = self.find(x)\n        y = self.find(y)\n        if x == y:\n            return\n        if self.parents[x] > self.parents[y]:\n            x, y = y, x\n        self.parents[x] += self.parents[y]\n        self.parents[y] = x\n    def size(self, x):\n        return -self.parents[self.find(x)]\n    def same(self, x, y):\n        return self.find(x) == self.find(y)\n\nN,K = LI()\na = np.array([LI() for _ in range(N)])\ngyou,retu = [],[]\nans = 1\nfor i,j in itertools.combinations(list(range(N)),2):\n    if (a[i,:]+a[j,:]<=K).all():\n        gyou.append((i,j))\nuf_gyou = UnionFind(N)\nfor x,y in gyou:\n    uf_gyou.union(x,y)\nfor x in uf_gyou.parents:\n    if x<=-2:\n        for i in range(2,abs(x)+1):\n            ans *= i\n            ans %= 998244353\na = a.T\nfor i,j in itertools.combinations(list(range(N)),2):\n    if (a[i,:]+a[j,:]<=K).all():\n        retu.append((i,j))\nuf_retu = UnionFind(N)\nfor x,y in retu:\n    uf_retu.union(x,y)\nfor x in uf_retu.parents:\n    if x<=-2:\n        for i in range(2,abs(x)+1):\n            ans *= i\n            ans %= 998244353\nprint(ans)\n"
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
