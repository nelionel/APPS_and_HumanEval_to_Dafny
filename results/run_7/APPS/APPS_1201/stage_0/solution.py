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
        _SRC = "from functools import lru_cache\n\n\ndef readints():\n    return [int(obj) for obj in input().strip().split()]\n\n\nclass Solver:\n    def main(self):\n        n = readints()[0]\n        self.t, self.d, self.p = [], [], []\n        for i in range(n):\n            t1, d1, p1 = readints()\n            self.t.append(t1)\n            self.d.append(d1)\n            self.p.append(p1)\n\n        self.backtrack = []\n        sd = max(self.d) + 1\n        for i in range(n+1):\n            self.backtrack.append([])\n            for j in range(sd):\n                self.backtrack[i].append(0)\n\n        triples = list(zip(self.t, self.d, self.p, list(range(1, n+1))))\n        triples = sorted(triples, key=lambda x: x[1])\n        self.t, self.d, self.p, self.indexes = [0], [0], [0], []\n        for i in range(n):\n            self.t.append(triples[i][0])\n            self.d.append(triples[i][1])\n            self.p.append(triples[i][2])\n            self.indexes.append(triples[i][3])\n\n        self.f = []\n        for i in range(n+1):\n            self.f.append([])\n            for j in range(sd):\n                self.f[i].append(0)\n\n        for i in range(1, n+1):\n            for d in range(sd):\n                if d - self.t[i] >= 0 and d < self.d[i] and self.t[i] < self.d[i]:\n                    data = self.f[i - 1][d - self.t[i]]\n                    if data + self.p[i] > self.f[i][d]:\n                        self.f[i][d] = data + self.p[i]\n                        self.backtrack[i][d] = i\n\n                data = self.f[i - 1][d]\n                if data > self.f[i][d]:\n                    self.f[i][d] = data\n                    self.backtrack[i][d] = 0\n\n        ans = 0\n        res = []\n        best = None\n        for i in range(sd):\n            data = self.f[n][i]\n            if data > ans:\n                ans = data\n                best = (n, i)\n\n        if best is None:\n            print('0\\n0\\n')\n            return\n\n        i = best[0]\n        s = best[1]\n        while i > 0:\n            if self.backtrack[i][s] != 0:\n                res.append(self.backtrack[i][s])\n                s -= self.t[self.backtrack[i][s]]\n            i -= 1\n\n        print(ans)\n        print(len(res))\n        print(' '.join(str(self.indexes[item - 1]) for item in reversed(res)))\n\n\nSolver().main()\n"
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
