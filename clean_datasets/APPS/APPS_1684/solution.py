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
        _SRC = "import math\n\n\nclass CodeforcesTask1147BSolution:\n    def __init__(self):\n        self.result = ''\n        self.n_m = []\n        self.points = []\n\n    def read_input(self):\n        self.n_m = [int(x) for x in input().split(\" \")]\n        for x in range(self.n_m[1]):\n            self.points.append([int(y) for y in input().split(\" \")])\n\n    def process_task(self):\n        can = False\n        segm = {}\n        for point in self.points:\n            segm[\"{0}_{1}\".format(*point)] = True\n            segm[\"{1}_{0}\".format(*point)] = True\n        for k in range(1, self.n_m[0]):\n            if not self.n_m[0] % k:\n                #print(k)\n                do = True\n                for p in self.points:\n                    a, b = (p[0] + k) % self.n_m[0], (p[1] + k) % self.n_m[0]\n                    if not a:\n                        a = self.n_m[0]\n                    if not b:\n                        b = self.n_m[0]\n                    if not \"{0}_{1}\".format(a, b) in segm:\n                        do = False\n                        break\n                if do:\n                    can = do\n                    break\n        self.result = \"Yes\" if can else \"No\"\n\n    def get_result(self):\n        return self.result\n\n\ndef __starting_point():\n    Solution = CodeforcesTask1147BSolution()\n    Solution.read_input()\n    Solution.process_task()\n    print(Solution.get_result())\n\n__starting_point()"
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
