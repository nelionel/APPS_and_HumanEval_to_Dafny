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
        _SRC = "class UnionFind:\n    def __init__(self, n):\n        self.par = [i for i in range(n + 1)]\n        self.rank = [0] * (n + 1)\n        self.size = [1] * (n + 1)\n\n    def find(self, x):\n        if self.par[x] == x:\n            return x\n        else:\n            self.par[x] = self.find(self.par[x])\n            return self.par[x]\n\n    def same_check(self, x, y):\n        return self.find(x) == self.find(y)\n\n    def union(self, x, y):\n        x = self.find(x)\n        y = self.find(y)\n        if self.rank[x] < self.rank[y]:\n            if self.same_check(x, y) != True:\n                self.size[y] += self.size[x]\n                self.size[x] = 0\n            self.par[x] = y\n        else:\n            if self.same_check(x, y) != True:\n                self.size[x] += self.size[y]\n                self.size[y] = 0\n            self.par[y] = x\n            if self.rank[x] == self.rank[y]:\n                self.rank[x] += 1\n\n    def siz(self, x):\n        x = self.find(x)\n        return self.size[x]\n\n\nN = int(input())\nUF = UnionFind(N)\nX = []\nY = []\nBranch = []\nfor i in range(N):\n    x, y = list(map(int, input().split()))\n    X.append((x, i))\n    Y.append((y, i))\nX.sort()\nY.sort()\nfor X1, X2 in zip(X, X[1:]):\n    Branch.append((X2[0] - X1[0], X1[1], X2[1]))\nfor Y1, Y2 in zip(Y, Y[1:]):\n    Branch.append((Y2[0] - Y1[0], Y1[1], Y2[1]))\nBranch.sort()\n\n# \u8ca0\u306e\u3068\u304d size, \u975e\u8ca0\u306e\u3068\u304d parent\npar = [-1] * N\nans = 0\nfor c, a, b in Branch:\n    if N <= 1:\n        break\n    if not UF.same_check(a, b):\n        UF.union(a, b)\n        ans += c\n        N -= 1\n\nprint(ans)\n\n"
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
