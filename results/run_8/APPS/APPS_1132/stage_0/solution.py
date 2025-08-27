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
        _SRC = "import re\nimport itertools\nfrom collections import Counter, deque\n\nclass Task:\n    n, m = 0, 0\n    graph = []\n    answer = \"\"\n\t\n    def getData(self):\n        self.n, self.m = [int(x) for x in input().split(' ')]\n        for i in range(0, self.m):\n            self.graph += [[int(x) for x in input().split(' ')]]\n\n        #inFile = open('input.txt', 'r')\n        #inFile.readline().rstrip()\n        #self.childs = inFile.readline().rstrip()\n\n    def solve(self):\n        graph = self.graph\n        vertexDegrees = [0] * (self.n + 1)\n        for edge in graph:\n            vertexDegrees[edge[0]] += 1\n            vertexDegrees[edge[1]] += 1\n        vertexDegrees = vertexDegrees[1:]\n        if vertexDegrees.count(2) == len(vertexDegrees):\n            self.answer = 'ring topology'\n            return\n        if vertexDegrees.count(1) == 2 and vertexDegrees.count(2) == \\\n                len(vertexDegrees) - 2:\n            self.answer = 'bus topology'\n            return\n        if vertexDegrees.count(1) == len(vertexDegrees) - 1:\n            self.answer = 'star topology'\n            return\n        self.answer = 'unknown topology'\n\n    def printAnswer(self):\n        print(re.sub(r'[\\[\\],]', '', str(self.answer)))\n        #print(self.answer[:6])\n        #outFile = open('output.txt', 'w')\n        #outFile.write(self.answer)\n\ntask = Task()\ntask.getData()\ntask.solve()\ntask.printAnswer()\n"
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
