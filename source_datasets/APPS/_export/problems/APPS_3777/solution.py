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
        _SRC = "import sys\nfrom operator import itemgetter\nreadline = sys.stdin.readline\n\nsys.setrecursionlimit(2*10**6)\nclass UF():\n    def __init__(self, num):\n        self.par = [-1]*num\n        self.size = [1]*num\n    def find(self, x):\n        if self.par[x] < 0:\n            return x\n        else:\n            x = self.par[x]\n            return self.find(x)\n    \n    def union(self, x, y):\n        rx = self.find(x)\n        ry = self.find(y)\n        if rx != ry:\n            if self.par[rx] < self.par[ry]:\n                self.par[ry] = rx\n                self.size[rx] += self.size[ry] \n            elif self.par[rx] > self.par[ry]:\n                self.par[rx] = ry\n                self.size[ry] += self.size[rx]\n            else:\n                self.par[rx] -= 1\n                self.par[ry] = rx\n                self.size[rx] += self.size[ry]\n        return\n\ndef parorder(Edge, p):\n    N = len(Edge)\n    Cs = [None]*N\n    par = [0]*N\n    par[p] = -1\n    stack = [p]\n    order = []\n    visited = set([p])\n    ast = stack.append\n    apo = order.append\n    while stack:\n        vn = stack.pop()\n        apo(vn)\n        for vf, cost in Edge[vn]:\n            if vf in visited:\n                continue\n            visited.add(vf)\n            par[vf] = vn\n            Cs[vf] = cost\n            ast(vf)\n    return par, order, Cs\n\ndef getcld(p):\n    res = [[] for _ in range(len(p))]\n    for i, v in enumerate(p[1:], 1):\n        res[v].append(i)\n    return res\n\nMOD = 10**9+7\nN, M = list(map(int, readline().split()))\nX = int(readline())\nEdge = []\nfor _ in range(M):\n    a, b, c = list(map(int, readline().split()))\n    a -= 1\n    b -= 1\n    Edge.append((c, a, b))\n\nEdge.sort(key = itemgetter(0))\n\nT = UF(N)\n\ncnt = 0\nidx = 0\ntEdge = [[] for _ in range(N)]\noEdge = []\nmst = 0\nwhile cnt < N-1:\n    while True:\n        cost, x, y = Edge[idx]\n        rx = T.find(x)\n        ry = T.find(y)\n        idx += 1\n        if rx != ry:\n            break\n        oEdge.append((cost, x, y))\n    cnt += 1\n    tEdge[x].append((y, cost))\n    tEdge[y].append((x, cost))\n    mst += cost\n    T.union(x, y)\nfor i in range(idx, M):\n    oEdge.append(Edge[i])\n    \n\nroot = 0\nP, L, Cs = parorder(tEdge, root)\n#C = getcld(P)\n\nLeng = [0]*N\nfor i in L[1:]:\n    p = P[i]\n    Leng[i] = 1 + Leng[p]\n\nDl = [list(range(N))] + [[P[i] for i in range(N)]]\ndepth = N.bit_length()\nfor _ in range(depth-1):\n    res = [-1]*N\n    for i in range(N):\n        a = Dl[-1][i]\n        if a != root and a != -1:\n            res[i] = Dl[-1][a]\n    Dl.append(res)\n\ndata = [[0]*N] + [[0 if i == root else Cs[i] for i in range(N)]]\n\nfor j in range(depth-1):\n    res = [0]*N\n    for i in range(N):\n        a = Dl[j+1][i]\n        if a != root and a != -1 and data[-1][a]:\n            res[i] = max(data[-1][i], data[-1][a])\n    data.append(res)\n\ndef query(u0, v0):\n    u, v = u0, v0\n    if Leng[u] > Leng[v]:\n        u, v = v, u\n    dif = Leng[v] - Leng[u]\n    res = 0\n    for i in range(dif.bit_length()):\n        if (1<<i) & dif:\n            res = max(res, data[i+1][v])\n            v = Dl[i+1][v]\n    ll = Leng[u].bit_length()\n    for i in range(ll):\n        k = ll-1-i\n        if Dl[k+1][v] != Dl[k+1][u]:\n            res = max(res, data[k+1][v], data[k+1][u])\n            u = Dl[k+1][u]\n            v = Dl[k+1][v]\n\n    if u != v:\n        res = max(res, Cs[v], Cs[u])\n        \n    return res\n\nif mst == X:\n    ans = (pow(2, N-1, MOD) - 2) * pow(2, M-(N-1), MOD) % MOD\nelse:\n    ans = 0\ncue = 0\nran = 0\ndec = 0\nfor c, u, v in oEdge:\n    me = query(u, v)\n    if mst + c - me < X:\n        dec += 1\n    elif mst + c - me == X:\n        cue += 1\n    else:\n        ran += 1\n\nans = (ans + 2*(pow(2, cue)-1)*pow(2, ran, MOD))%MOD\n\nprint(ans)\n"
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
