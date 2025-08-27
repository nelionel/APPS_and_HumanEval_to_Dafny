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
        _SRC = "class Solution:\n    def __init__(self):\n        self.n, self.k = list(map(int, input().split()))\n        self.s = [input() for i in range(0, self.n)]\n        self.state = [\n            (119, 6),\n            (36, 2),\n            (93, 5),\n            (109, 5),\n            (46, 4),\n            (107, 5),\n            (123, 6),\n            (37, 3),\n            (127, 7),\n            (111, 6),\n        ]\n        self.p = []\n        self.dp = [[False for j in range(0, self.k + 1)] for i in range(0, self.n)]\n\n    def solve(self):\n        for a in self.s:\n            state = int(a[::-1], 2)\n            stick = a.count(\"1\")\n            v = []\n            for i, (dState, dStick) in enumerate(self.state):\n                if dState & state == state:\n                    v.append((i, dStick - stick))\n            self.p.append(v)\n\n        for i in range(self.n - 1, -1, -1):\n            for j, stick in self.p[i]:\n                if i == self.n - 1:\n                    if stick <= self.k:\n                        self.dp[i][stick] = True\n                else:\n                    for d in range(stick, self.k + 1):\n                        self.dp[i][d] |= self.dp[i + 1][d - stick]\n        if not self.dp[0][self.k]:\n            return \"-1\"\n\n        result = \"\"\n\n        for i, v in enumerate(self.p):\n            for j, stick in v[::-1]:\n                ok = (self.k == stick) if i == self.n - 1 else (self.k >= stick and self.dp[i + 1][self.k - stick])\n                if ok:\n                    self.k -= stick\n                    result += str(j)\n                    break\n        return result\n            \n\nprint(Solution().solve())\n\n"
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
