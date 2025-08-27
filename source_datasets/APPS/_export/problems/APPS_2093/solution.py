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
        _SRC = "import sys\n\nclass RangeBit:\n    def __init__(self, n):\n        sz = 1\n        while n >= sz:\n            sz *= 2\n        self.size = sz\n        self.dataAdd = [0 for _ in range(sz)]\n        self.dataMul = [0 for _ in range(sz)]\n\n    def sum(self, i):\n        assert i > 0\n        add, mul, start = 0, 0, i\n        while i > 0:\n            add += self.dataAdd[i]\n            mul += self.dataMul[i]\n            i -= i & -i\n        return mul * start + add\n\n    def add(self, left, right, by):\n        assert 0 < left <= right\n        self._add(left, by, -by * (left - 1))\n        self._add(right, -by, by * right)\n\n    def _add(self, i, mul, add):\n        assert i > 0\n        while i < self.size:\n            self.dataAdd[i] += add\n            self.dataMul[i] += mul\n            i += i & -i\n\nn = int(input())\nl = list(map(int, sys.stdin.readline().split()))\n\nqueries = []\nfor i in range(n):\n    if min(l[i], n) >= i+2:\n        queries.append((i+2, min(l[i], n), i+1))\n\nresult = 0\n\na = sorted(list(zip(list(range(1, n+1)), l)) + queries, key=lambda x:(-x[-1], len(x)))\nft = RangeBit(n+1)\n\nfor el in a:\n    #print(el)\n    if len(el) == 2: #update\n        ind, val = el\n        ft.add(ind, ind, 1)\n    else: #query\n        fr, to, val = el\n        # print(fr, to, val)\n        # print(ft.sum(to) - (ft.sum(fr - 1) if fr > 1 else 0))\n        result += ft.sum(to) - (ft.sum(fr - 1) if fr > 1 else 0)\n\nprint(result)\n"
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
