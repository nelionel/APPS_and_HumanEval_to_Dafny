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
        _SRC = "3\n\nclass Matrix:\n    def __init__(self, n, m, arr=None):\n        self.n = n\n        self.m = m\n        self.arr = [[0] * m for i in range(n)]\n        if arr is not None:\n            for i in range(n):\n                for j in range(m):\n                    self.arr[i][j] = arr[i][j]\n\n    def __mul__(self, other):\n        assert self.m == other.n\n        ans = Matrix(self.n, other.m)\n        for i in range(self.n):\n            for j in range(other.m):\n                for k in range(self.m):\n                    ans.arr[i][j] = (ans.arr[i][j] + self.arr[i][k] * other.arr[k][j]) % (10 ** 9 + 7)\n        return ans\n\n    def __imul__(self, other):\n        self = self * other\n        return self\n\n    def __pow__(self, n):\n        if n == 0:\n            ans = Matrix(self.n, self.n)\n            for i in range(self.n):\n                ans.arr[i][i] = 1\n            return ans\n        elif n & 1 == 1:\n            return self * (self ** (n - 1))\n        else:\n            t = self ** (n >> 1)\n            return t * t\n\n    def __ipow__(self, n):\n        self = self ** n\n        return self\n\n    def __eq__(self, other):\n        if self.n != other.n or self.m != other.m:\n            return False\n        for i in range(self.n):\n            for j in range(self.m):\n                if self.arr[i][j] != other.arr[i][j]:\n                    return False\n        return True\n\n\ndef fpow(a, n):\n    if n == 0:\n        return 1\n    elif n & 1 == 1:\n        return (a * fpow(a, n - 1)) % (10 ** 9 + 7)\n    else:\n        t = fpow(a, n >> 1)\n        return (t * t) % (10 ** 9 + 7)\n\n\ntransform = Matrix(2, 2, [[1, 1], [0, 4]])\nmtx = transform\n\nk = int(input())\na = list(map(int, input().split()))\n\"\"\"\nf = False\nfor j in a:\n    if j % 2 == 0:\n        f = True\n        break\nif f:\n    print(a)\n    tp = 1\n    for j in a:\n        if f and j % 2 == 0:\n            j //= 2\n            f = False\n        print(j)\n        mtx **= j\n    ans = Matrix(2, 1, [[0], [1]])\n    ans = mtx * ans\n    print(ans.arr)\n    print(\"%d/%d\" % (ans.arr[0][0], ans.arr[1][0]))\n\"\"\"\n\nx = 1\nfor j in a:\n    x = (x * j) % (10 ** 9 + 6)\n\nx = (x - 1) % (10 ** 9 + 6)\n\nif x % 2 == 0:\n    ans = (transform ** (x // 2)) * Matrix(2, 1, [[0], [1]])\n    print(\"%d/%d\" % (ans.arr[0][0], fpow(2, x)))\nelse:\n    y = (x - 1) % (10 ** 9 + 6)\n    ans = (transform ** (y // 2)) * Matrix(2, 1, [[0], [1]])\n    print(\"%d/%d\" % ((ans.arr[0][0] * 2 + 1) % (10 ** 9 + 7), (ans.arr[1][0] * 2) % (10 ** 9 + 7)))\n    \n"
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
