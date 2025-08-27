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
        _SRC = "import re\nimport itertools\nfrom collections import Counter\n\nclass Task:\n    n = 0\n    answer = \"\"\n\t\n    def getData(self):\n        self.n = int(input())\n\t\n    def solve(self):\n        n = self.n\n        if n < 3:\n            self.answer = \"-1\"\n            return\n        if n == 3:\n            self.answer = \"210\"\n            return\n        tenRemainders = [1, 3, 2, 6, 4, 5]\n        for x in range(0, 100):\n            if (tenRemainders[(n - 1) % 6] + x * 10) % 7 == 0 and \\\n                    (1 + x // 10 + x % 10) % 3 == 0:\n                self.answer = '1' + '0' * (n - 4)\n                self.answer += '0' + str(x) if (x < 10) else str(x)\n                self.answer += '0'\n                return\n\n    def printAnswer(self):\n        print(self.answer)\n\ntask = Task();\ntask.getData();\ntask.solve();\ntask.printAnswer();\n"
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
