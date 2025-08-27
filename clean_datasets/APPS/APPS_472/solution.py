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
        _SRC = "import re\nimport itertools\nfrom collections import Counter, deque\n\nclass Task:\n    maxDigitSum = 18 * 9\n    n = 0\n    answer = \"\" \n\t\n    def getData(self):\n        self.n = int(input())\n        #inFile = open('input.txt', 'r')\n        #inFile.readline().rstrip()\n        #self.childs = inFile.readline().rstrip()\n\n    def solve(self):\n        if self.n == 1:\n            self.answer = '-1'\n            return\n\n        xL, xR = 0, self.n\n        while xL + self.maxDigitSum < xR:\n            xM = (xL + xR) // 2\n            if xM**2 + self.digitSum(xM) * xM < self.n:\n                for x in range(xM - 1, max(xL, xM - self.maxDigitSum) - 1, -1):\n                    if x**2 + self.digitSum(x) * x == self.n:\n                        self.answer = x\n                        return\n                xL = xM\n            else:\n                for x in range(xM + 1, min(xR, xM + self.maxDigitSum) + 1):\n                    if x**2 + self.digitSum(x) * x == self.n:\n                        self.answer = x\n                        return\n                xR = xM\n        for x in range(xL, xR + 1):\n            if x**2 + self.digitSum(x) * x == self.n:\n                self.answer = x\n                return\n        self.answer = -1\n\n    def digitSum(self, n):\n        return sum([int(x) for x in str(n)])\n\n    def printAnswer(self):\n        print(self.answer)\n        #outFile = open('output.txt', 'w')\n        #outFile.write(self.answer)\n\ntask = Task()\ntask.getData()\ntask.solve()\ntask.printAnswer()\n"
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
