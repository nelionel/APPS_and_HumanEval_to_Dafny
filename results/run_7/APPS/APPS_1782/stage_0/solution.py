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
        _SRC = "import re\nimport itertools\nfrom collections import Counter, deque\n\nclass Task:\n    n, k = 0, 0\n    answer = []\n\t\n    def getData(self):\n        self.n, self.k = [int(x) for x in input().split(' ')]\n        #inFile = open('input.txt', 'r')\n        #inFile.readline().rstrip()\n        #self.childs = inFile.readline().rstrip()\n\n    def solve(self):\n        n, k = self.n, self.k\n        if n < 3 * k:\n            self.answer = '-1'\n            return\n\n        keeper = 1\n        while keeper < k:\n            self.answer += [keeper, keeper, keeper + 1]\n            self.answer += [keeper, keeper + 1, keeper + 1]\n            keeper += 2\n        if keeper > k:\n            self.answer += [k] * (n - len(self.answer))\n            return\n        else:\n            self.answer += [keeper] * (n - len(self.answer))\n            self.answer[-1] = 1\n            self.answer[3] = keeper\n\n    def printAnswer(self):\n        print(re.sub(r'[\\[\\],]', '', str(self.answer)))\n        #print(self.answer[:6])\n        #outFile = open('output.txt', 'w')\n        #outFile.write(self.answer)\n\ntask = Task()\ntask.getData()\ntask.solve()\ntask.printAnswer()\n"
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
