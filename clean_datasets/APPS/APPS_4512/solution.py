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
        _SRC = "# -*- coding: utf-8 -*-\n\nimport sys\nfrom operator import add\n\ndef input(): return sys.stdin.readline().strip()\ndef list2d(a, b, c): return [[c] * b for i in range(a)]\ndef list3d(a, b, c, d): return [[[d] * c for j in range(b)] for i in range(a)]\ndef list4d(a, b, c, d, e): return [[[[e] * d for j in range(c)] for j in range(b)] for i in range(a)]\ndef ceil(x, y=1): return int(-(-x // y))\ndef INT(): return int(input())\ndef MAP(): return list(map(int, input().split()))\ndef LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]\ndef Yes(): print('Yes')\ndef No(): print('No')\ndef YES(): print('YES')\ndef NO(): print('NO')\nsys.setrecursionlimit(10 ** 9)\nINF = float('inf')\nMOD = 10 ** 9 + 7\n\nclass SegTree:\n \n    def __init__(self, n, func, init):\n\n        self.n = n\n        self.func = func\n        self.init = init\n\n        n2 = 1\n        while n2 < n:\n            n2 <<= 1\n        self.n2 = n2\n        self.tree = [self.init] * (n2 << 1)\n \n    def update(self, i, x):\n\n        i += self.n2\n        self.tree[i] = x\n        while i > 1:\n            self.tree[i >> 1] = x = self.func(x, self.tree[i ^ 1])\n            i >>= 1\n \n    def query(self, a, b):\n\n        l = a + self.n2\n        r = b + self.n2\n        s = self.init\n        while l < r:\n            if r & 1:\n                r -= 1\n                s = self.func(s, self.tree[r])\n            if l & 1:\n                s = self.func(s, self.tree[l])\n                l += 1\n            l >>= 1\n            r >>= 1\n        return s\n\nA = [ord(s)-97 for s in list(input())]\nN = len(A)\n\nst = [None] * 26\nfor i in range(26):\n    st[i] = SegTree(N, add, 0)\nfor i, a in enumerate(A):\n    st[a].update(i, 1)\n\nfor _ in range(INT()):\n    a, b, c = input().split()\n    if a == '1':\n        b = int(b)\n        cur = A[b-1]\n        nxt = ord(c) - 97\n        st[cur].update(b-1, 0)\n        st[nxt].update(b-1, 1)\n        A[b-1] = nxt\n    else:\n        b = int(b)\n        c = int(c)\n        cnt = 0\n        for i in range(26):\n            if st[i].query(b-1, c) >= 1:\n                cnt += 1\n        print(cnt)\n"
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
