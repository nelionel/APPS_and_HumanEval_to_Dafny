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
        _SRC = "import sys\n\nclass SegmTree():\n    def __init__(self, array=None):\n        size = len(array)\n        N = 1\n        while N < size:\n            N <<= 1\n        self.N = N\n        self.tree = [0] * (2*self.N)\n        for i in range(size):\n            self.tree[i+self.N] = array[i]\n        self.build()\n\n    def build(self):\n        for i in range(self.N - 1, 0, -1):\n            self.tree[i] = self.tree[i<<1] + self.tree[i<<1|1]\n \n    def add(self, i, value=1):\n        i += self.N\n        while i > 0:\n            self.tree[i] += value\n            i >>= 1\n    \n    def get_sum(self, l, r):\n        N = self.N\n        l += N\n        r += N\n        result = 0\n        while l < r:\n            if l & 1:\n                result += self.tree[l]\n                l += 1\n            if r & 1:\n                r -= 1\n                result += self.tree[r]\n            l >>= 1\n            r >>= 1\n        return result\n    \n    def find_kth_nonzero(self, k):\n        i = 1\n        if k < 1 or k > self.tree[1]:\n            return -1\n        while i < self.N:\n            i <<= 1\n            if self.tree[i] < k:\n                k -= self.tree[i]\n                i |= 1\n        return i - self.N\n\nreader = (line.rstrip() for line in sys.stdin)\ninput = reader.__next__\n\nn = int(input())\np = list(map(int, input().split()))\nq = list(map(int, input().split()))\n\nord_p = [0] * n\nord_q = [0] * n\n\nst = SegmTree([1] * n)\nfor i, val in enumerate(p):\n    ord_p[i] = st.get_sum(0, val)\n    st.add(val, -1)\n\nst = SegmTree([1] * n)\nfor i, val in enumerate(q):\n    ord_q[i] = st.get_sum(0, val)\n    st.add(val, -1)\n\ntransfer = 0\nfor i in range(n-1, -1, -1):\n    radix = n-i\n    ord_p[i] = ord_p[i] + ord_q[i] + transfer\n    if ord_p[i] < radix:\n        transfer = 0\n    else:\n        transfer = 1\n        ord_p[i] -= radix\n\nst = SegmTree([1] * n)\nfor i in range(n):\n    k = ord_p[i] + 1\n    ord_q[i] = st.find_kth_nonzero(k)\n    st.add(ord_q[i], -1)\n\nprint(*ord_q)\n"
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
