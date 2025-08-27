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
        _SRC = "def xmax(x, y):\n    if x[1] > y[1]:\n        return x\n    return y\n\nclass SegTree:\n    def __init__(self, init_val, n, ide_ele, seg_func):\n        self.segfunc = seg_func\n        self.num = 2**(n-1).bit_length()\n        self.ide_ele = ide_ele\n        self.seg=[self.ide_ele]*2*self.num\n        for i in range(n):\n            self.seg[i+self.num-1]=init_val[i]    \n        for i in range(self.num-2,-1,-1) :\n            self.seg[i]=self.segfunc(self.seg[2*i+1],self.seg[2*i+2]) \n        \n    def update(self, k, x):\n        ll = k\n        k += self.num-1\n        self.seg[k] = (ll, self.seg[k][1] + x)\n        while k+1:\n            k = (k-1)//2\n            self.seg[k] = self.segfunc(self.seg[k*2+1],self.seg[k*2+2])\n\n    def update2(self, k, x):\n        k += self.num-1\n        self.seg[k] = x\n        while k+1:\n            k = (k-1)//2\n            self.seg[k] = self.segfunc(self.seg[k*2+1],self.seg[k*2+2])\n        \n    def query(self, p, q):\n        if q<=p:\n            return self.ide_ele\n        p += self.num-1\n        q += self.num-2\n        res=self.ide_ele\n        while q-p>1:\n            if p&1 == 0:\n                res = self.segfunc(res,self.seg[p])\n            if q&1 == 1:\n                res = self.segfunc(res,self.seg[q])\n                q -= 1\n            p = p//2\n            q = (q-1)//2\n        if p == q:\n            res = self.segfunc(res,self.seg[p])\n        else:\n            res = self.segfunc(self.segfunc(res,self.seg[p]),self.seg[q])\n        return res\n\nimport sys;input=sys.stdin.readline\nN, M = list(map(int, input().split()))\nX = list(map(int, input().split()))\nsts = [[] for _ in range(N)]\nfor i in range(1, M+1):\n    a, b = list(map(int, input().split()))\n    sts[a-1].append((i, b-1))\n    sts[b-1].append((i, a-1))\n    X[a-1] -= 1\n    X[b-1] -= 1\nminf = -(10 ** 18)-1\nss = SegTree([(i, x) for i, x in enumerate(X)], N, (-1, minf), xmax)\nf = False\nR = []\nvs = set()\nwhile True:\n    j, mx = ss.query(0, N)\n    if mx<0:\n        f=True\n        break\n    while sts[j]:\n        i, co = sts[j].pop()\n        if i in vs:\n            continue\n        vs.add(i)\n        ss.update(co, 1)\n        R.append(i)\n    if len(R) == M:\n        break\n    ss.update2(j, (j, minf))\n\nif f or len(R) != M:\n    print(\"DEAD\")\nelse:\n    print(\"ALIVE\")\n    print(*R[::-1])\n"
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
