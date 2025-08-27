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
        _SRC = "class UnionFindVerSize():\n    def __init__(self, N):\n        self._parent = [n for n in range(0, N)]\n        self._size = [1] * N\n        self.group = N\n\n    def find_root(self, x):\n        if self._parent[x] == x: return x\n        self._parent[x] = self.find_root(self._parent[x])\n        stack = [x]\n        while self._parent[stack[-1]]!=stack[-1]:\n            stack.append(self._parent[stack[-1]])\n        for v in stack:\n            self._parent[v] = stack[-1]\n        return self._parent[x]\n\n    def unite(self, x, y):\n        gx = self.find_root(x)\n        gy = self.find_root(y)\n        if gx == gy: return\n\n        self.group -= 1\n\n        if self._size[gx] < self._size[gy]:\n            self._parent[gx] = gy\n            self._size[gy] += self._size[gx]\n        else:\n            self._parent[gy] = gx\n            self._size[gx] += self._size[gy]\n\n    def get_size(self, x):\n        return self._size[self.find_root(x)]\n\n    def is_same_group(self, x, y):\n        return self.find_root(x) == self.find_root(y)\n\nimport sys\n\ninput = sys.stdin.readline\n\nfor _ in range(int(input())):\n    N,M = list(map(int,input().split()))\n    uf = UnionFindVerSize(N)\n    for _ in range(M):\n        a,b = list(map(int,input().split()))\n        uf.unite(a-1,b-1)\n\n    if N%2==1:\n        all = N*(N-1)//2-M\n        if all%2==0:\n            print(\"Second\")\n        else:\n            print(\"First\")\n    else:\n        all = N*(N-1)//2-M\n        s1 = uf.get_size(0)\n        sN = uf.get_size(N-1)\n        if s1%2==sN%2:\n            if s1%2==0:\n                if all%2==0:\n                    print(\"Second\")\n                else:\n                    print(\"First\")\n            else:\n                if all%2==1:\n                    print(\"Second\")\n                else:\n                    print(\"First\")\n        else:\n            print(\"First\")\n\n#odd,even->even,even first\n#odd,even->odd,odd first\n#odd,odd->even,even second\n#odd,odd->odd,odd first\n#even,even->even,even first\n#even,even->odd,odd second\n"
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
