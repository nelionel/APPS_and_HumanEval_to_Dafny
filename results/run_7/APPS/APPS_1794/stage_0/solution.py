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
        _SRC = "MAX_N = 100000\n\ndef maxi(a, b):\n    if a[0] > b[0]:\n        return a\n    else:\n        return b\n\nclass Segment_Tree:\n    def init(self, left, right, data, leftbound, rightbound):\n        self.data = data\n        self.left = left\n        self.right = right\n        self.leftbound = leftbound\n        self.rightbound = rightbound\n        return self\n    def build(self, a, leftbound, rightbound):\n        #print(leftbound, rightbound, a)\n        if len(a) == 0:\n            return self.init(-1, -1, [0, -1], MAX_N + 1, -1)\n        elif len(a) == 1:\n            return self.init(-1, -1, a[0], leftbound, rightbound)\n        else:\n            middle = (leftbound + rightbound) // 2\n            self.left = Segment_Tree()\n            self.right = Segment_Tree()\n            return self.init(self.left.build(a[:middle - leftbound], leftbound, middle), self.right.build(a[middle - leftbound:], middle, rightbound), maxi(self.left.data, self.right.data), leftbound, rightbound)\n    def get(self, l, r):\n        if l <= self.leftbound and r >= self.rightbound:\n            return self.data\n        elif l < self.left.rightbound and r > self.right.leftbound:\n            return maxi(self.left.get(l, r), self.right.get(l, r))\n        elif l >= self.right.leftbound:\n            return self.right.get(l, r)\n        else:\n            return self.left.get(l, r)\n            \nn = int(input())\na = list(map(int, input().split())) + [n]\na = [[a[i] - 1, i] for i in range(n)]\nTree = Segment_Tree()\nTree.build(a, 0, n)\ndp = [0] * n\nans = 0\nfor i in range(n - 2, -1, -1):\n    m = Tree.get(i + 1, a[i][0] + 1)[1]\n    dp[i] = dp[m] - (a[i][0] - m) + n - i - 1;\n    ans += dp[i]\nprint(ans)\n"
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
