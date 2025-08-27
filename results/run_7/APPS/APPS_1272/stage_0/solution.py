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
        _SRC = "N, M = map(int, input().split())\nEdge = []\nfor i in range(M):\n    a, b = map(int, input().split())\n    a, b = a - 1, b - 1\n    Edge.append([a, b])\n\n\nclass UnionFind:\n    def __init__(self, n):\n        self.par = [i for i in range(n)]\n        self.rank = [0] * n\n        self.size = [1] * n\n\n    # \u691c\u7d22\n    def find(self, x):\n        if self.par[x] == x:\n            return x\n        else:\n            self.par[x] = self.find(self.par[x])\n            return self.par[x]\n\n    # \u4f75\u5408\n    def union(self, x, y):\n        x = self.find(x)\n        y = self.find(y)\n\n        if x == y:\n            return\n\n        if self.rank[x] < self.rank[y]:\n            self.par[x] = y\n            self.size[y] += self.size[x]\n            self.size[x] = 0\n        else:\n            self.par[y] = x\n            self.size[x] += self.size[y]\n            self.size[y] = 0\n            if self.rank[x] == self.rank[y]:\n                self.rank[x] += 1\n\n    # \u540c\u3058\u96c6\u5408\u306b\u5c5e\u3059\u308b\u304b\u5224\u5b9a\n    def same(self, x, y):\n        return self.find(x) == self.find(y)\n\n    # \u3059\u3079\u3066\u306e\u9802\u70b9\u306b\u5bfe\u3057\u3066\u89aa\u3092\u691c\u7d22\u3059\u308b\n    def all_find(self):\n        for n in range(len(self.par)):\n            self.find(n)\n\n\nUF = UnionFind(N)\nScore = N * (N - 1) // 2\nans = []\nwhile Edge:\n    ans.append(Score)\n    a, b = Edge.pop()\n    pa, pb = UF.find(a), UF.find(b)\n    if not UF.same(pa, pb):\n        Score -= (UF.size[pa] * UF.size[pb])\n    UF.union(a, b)\n\nprint(*ans[::-1], sep='\\n')\n"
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
