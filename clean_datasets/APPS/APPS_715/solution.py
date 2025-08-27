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
        _SRC = "\"\"\"\nCodeforces Round 250 Div 2 Problem A\n\nAuthor  : chaotic_iak\nLanguage: Python 3.3.4\n\"\"\"\n\nclass IOHandlerObject(object):\n    def getInput(self, mode=2):\n        # 0: String\n        # 1: List of strings\n        # 2: List of integers\n        inputs = input().strip()\n        if mode == 0:\n            return inputs\n        if mode == 1:\n            return inputs.split()\n        if mode == 2:\n            return [int(x) for x in inputs.split()]\n\n    def writeOutput(self, s=\"\\n\"):\n        if isinstance(s, list): s = \" \".join(s)\n        print(s)\n\nIOHandler = IOHandlerObject()\ng = IOHandler.getInput\nw = IOHandler.writeOutput\n\n############################## SOLUTION ##############################\na,b,c,d = g(0),g(0),g(0),g(0)\nr = [(len(a)-2,0), (len(b)-2,1), (len(c)-2,2), (len(d)-2,3)]\nr.sort()\nt = -1\nif r[0][0]*2 <= r[1][0]: t = r[0][1]\nif r[3][0] >= r[2][0] * 2:\n    if not t+1:\n        t = r[3][1]\n    else:\n        t = 5\n\nif t == -1 or t == 5:\n    print(\"C\")\nelse:\n    print(chr(65+t))"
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
