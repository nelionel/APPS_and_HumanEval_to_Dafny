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
        _SRC = "import re\nimport itertools\nfrom collections import Counter\n\nclass Task:\n    n, m = 0, 0\n    petyaScore = 0\n    vasyaScore = 0\n\t\n    def getData(self):\n        self.n, self.m = [int(x) for x in input().split(\" \")]\n\t\n    def solve(self):\n        n = self.n\n        m = self.m\n\n        if n != m:\n            self.vasyaScore = min(n, m)\n        else:\n            self.vasyaScore = min(n, m)\n        self.petyaScore = self.n + self.m - 1 - self.vasyaScore \n\n    def printAnswer(self):\n        print(self.petyaScore, self.vasyaScore)\n\ntask = Task();\ntask.getData();\ntask.solve();\ntask.printAnswer();\n"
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
