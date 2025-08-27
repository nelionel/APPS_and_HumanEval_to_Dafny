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
        _SRC = "# AC\nimport sys\n\n\nclass Main:\n    def __init__(self):\n        self.buff = None\n        self.index = 0\n\n    def __next__(self):\n        if self.buff is None or self.index == len(self.buff):\n            self.buff = sys.stdin.readline().split()\n            self.index = 0\n        val = self.buff[self.index]\n        self.index += 1\n        return val\n\n    def next_int(self):\n        return int(next(self))\n\n    def cal(self, s):\n        if len(s) == 1:\n            return s[0]\n        if s[0] == 0:\n            return self.cal(s[1:])\n        v = 1\n        for c in s:\n            v *= c\n        return v\n\n    def solve(self):\n        n = self.next_int()\n        t = self.next_int()\n        ii = 0\n        tt = 10000000\n        for i in range(0, n):\n            fr = self.next_int()\n            d = self.next_int()\n            if fr < t:\n                fr += (t - fr + d - 1) // d * d\n            if fr < tt:\n                tt = fr\n                ii = i\n        print(ii + 1)\n\n\ndef __starting_point():\n    Main().solve()\n\n__starting_point()"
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
