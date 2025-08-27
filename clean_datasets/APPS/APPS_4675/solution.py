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
        _SRC = "# Enter your code here. Read input from STDIN. Print output to \n\n\nimport math\n\nclass ComplexNumber(object): \n    def __init__(self, real, compl): \n        self.real = real \n        self.compl = compl\n        pass\n    def __str__(self):\n        if (self.compl >= 0):\n            return '{0:.2f}'.format(self.real) +'+'+ '{0:.2f}'.format(self.compl) +'i' \n        return '{0:.2f}'.format(self.real) +'-'+ '{0:.2f}'.format(abs(self.compl)) +'i' \n    def __add__(x, y):\n        return ComplexNumber(x.real+y.real, x.compl+y.compl)\n    def __sub__(x, y):\n        return ComplexNumber(x.real-y.real, x.compl-y.compl)\n    def __mul__(x, y):\n        return ComplexNumber(x.real*y.real - x.compl*y.compl, x.compl*y.real + x.real*y.compl)\n    def __truediv__(x, y):\n        return ComplexNumber((x.real*y.real + x.compl*y.compl) / (y.real*y.real + y.compl*y.compl), \n                             (x.compl*y.real - x.real*y.compl) / (y.real*y.real + y.compl*y.compl))\n    def mod(self):\n        return ComplexNumber(math.sqrt(self.real*self.real + self.compl*self.compl), 0)\n    \nhelp = list(map(float, input().split(' ')))   \nx = ComplexNumber(help[0], help[1])    \nhelp = list(map(float, input().split(' ')))   \ny = ComplexNumber(help[0], help[1])    \n\nprint(x+y)\nprint(x-y)\nprint(x*y)\nprint(x/y)\nprint(x.mod())\nprint(y.mod())"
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
