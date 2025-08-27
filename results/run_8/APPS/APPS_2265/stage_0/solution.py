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
        _SRC = "# AC\nimport sys\nsys.setrecursionlimit(1000000)\n\n\nclass Main:\n    def __init__(self):\n        self.buff = None\n        self.index = 0\n\n    def __next__(self):\n        if self.buff is None or self.index == len(self.buff):\n            self.buff = self.next_line()\n            self.index = 0\n        val = self.buff[self.index]\n        self.index += 1\n        return val\n\n    def next_line(self):\n        return sys.stdin.readline().split()\n\n    def next_ints(self):\n        return [int(x) for x in sys.stdin.readline().split()]\n\n    def next_int(self):\n        return int(next(self))\n\n    def solve(self):\n        a = next(self)\n        b = next(self)\n        d = 0\n        g = 0\n        for i in range(len(b)):\n            if a[i] != b[i]:\n                d += 1\n            if i > 0 and b[i] != b[i - 1]:\n                g += 1\n        ans = 1 if d % 2 == 0 else 0\n        for i in range(len(b), len(a)):\n            if a[i] != b[-1]:\n                d += 1\n            if a[i - len(b)] != b[0]:\n                d += 1\n            d += g\n            if d % 2 == 0:\n                ans += 1\n        print(ans)\n\n\ndef __starting_point():\n    Main().solve()\n\n__starting_point()"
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
