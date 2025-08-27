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
        _SRC = "import re\nimport itertools\nfrom collections import Counter\n\nclass Task:\n    strings = []\n    answer = \"\"\n\t\n    def getData(self):\n        numberOfStrings = int(input())\n        for i in range(0, numberOfStrings):\n            self.strings += [input()]\n\t\n    def solve(self):\n        badStrings = set()\n        for current in self.strings:\n            for left in range(0, len(current)):\n                for right in range(left + 1, len(current) + 1):\n                    badStrings.add(current[left : right])\n        alphabet = []\n        for character in range(ord('a'), ord('z') + 1):\n            alphabet += [chr(character)]\n        \n        for answerLength in range(1, 21 + 1):\n            for p in itertools.product(alphabet, repeat = answerLength):\n                string = re.sub(\"[^\\w]\", \"\", str(p));\n                if string not in badStrings:\n                    self.answer = string\n                    return\n\n    def printAnswer(self):\n        print(self.answer)\n\ntask = Task();\ntask.getData();\ntask.solve();\ntask.printAnswer();\n"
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
