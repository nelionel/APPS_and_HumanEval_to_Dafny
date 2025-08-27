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
        _SRC = "import re\nimport itertools\nfrom collections import Counter, deque\n\nclass Task:\n    a = []\n    d = 0\n    answer = 0\n\t\n    def getData(self):\n        n, m, self.d = [int(x) for x in input().split(' ')]\n        for _ in range(n):\n            self.a += [int(x) for x in input().split(' ')]\n        #inFile = open('input.txt', 'r')\n        #inFile.readline().rstrip()\n        #self.childs = inFile.readline().rstrip()\n\n    def solve(self):\n        a = self.a\n\n        for x in a:\n            if x % self.d != a[0] % self.d:\n                self.answer = -1\n                return\n        \n        a = [x // self.d for x in a]\n        a.sort()\n        \n        d = [sum(a)] + [0 for _ in range(1, a[-1] + 1)]\n        \n        lessCurrentLevel = 0\n        counter = Counter(a)\n        \n        for level in range(1, a[-1] + 1):\n            lessCurrentLevel += counter[level - 1]\n            d[level] = d[level - 1] + lessCurrentLevel - \\\n                    (len(a) - lessCurrentLevel)\n        self.answer = min(d)\n\n    def solve2(self):\n        a, d = self.a, self.d\n        for i in range(1, len(a)):\n            if a[i] % d != a[0] % d:\n                self.answer = -1\n                return\n        a = [x // d for x in a]\n        d = [abs(a[0] - i) for i in range(10000 + 1)]\n        for i in range(1, len(a)):\n            for j in range(0, len(d)):\n                d[j] += abs(a[i] - j)\n        self.answer = min(d)\n\n    def printAnswer(self):\n        print(self.answer)\n        #print(re.sub('[\\[\\],]', '', str(self.answer)))\n        #outFile = open('output.txt', 'w')\n        #outFile.write(self.answer)\n\ntask = Task()\ntask.getData()\ntask.solve()\ntask.printAnswer()\n"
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
