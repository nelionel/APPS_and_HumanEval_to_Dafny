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
        _SRC = "# AC\nimport sys\n\n\nclass Main:\n    def __init__(self):\n        self.buff = None\n        self.index = 0\n\n    def __next__(self):\n        if self.buff is None or self.index == len(self.buff):\n            self.buff = self.next_line()\n            self.index = 0\n        val = self.buff[self.index]\n        self.index += 1\n        return val\n\n    def next_line(self, _map=str):\n        return list(map(_map, sys.stdin.readline().split()))\n\n    def next_int(self):\n        return int(next(self))\n\n    def solve(self):\n        n = self.next_int()\n        x = sorted([self.next_int() for _ in range(0, n)])\n        ml = -1\n        _i = 0\n        _j = 0\n        j = 0\n        for i in range(0, n):\n            j = max(j, i)\n            while j + 1 < n and x[j + 1] == x[i]:\n                j += 1\n            while j + 2 < n and x[j + 2] == x[j] + 1:\n                j += 2\n                while j + 1 < n and x[j + 1] == x[j]:\n                    j += 1\n            jj = j\n            if j + 1 < n and x[j + 1] == x[j] + 1:\n                jj += 1\n            if jj - i > ml:\n                ml = jj - i\n                _i = i\n                _j = jj\n        a = []\n        b = []\n        i = _i\n        while i <= _j:\n            a.append(x[i])\n            i += 1\n            while i <= _j and x[i] == a[-1]:\n                b.append(x[i])\n                i += 1\n        print(ml + 1)\n        print(' '.join([str(x) for x in (a + b[::-1])]))\n\n\ndef __starting_point():\n    Main().solve()\n\n__starting_point()"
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
