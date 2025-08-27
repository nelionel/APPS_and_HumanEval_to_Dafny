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
        _SRC = "# AC\nimport sys\n\n\nclass Main:\n    def __init__(self):\n        self.buff = None\n        self.index = 0\n\n    def __next__(self):\n        if self.buff is None or self.index == len(self.buff):\n            self.buff = sys.stdin.readline().split()\n            self.index = 0\n        val = self.buff[self.index]\n        self.index += 1\n        return val\n\n    def next_int(self):\n        return int(next(self))\n\n    def solve(self):\n        n = self.next_int()\n        x = [self.next_int() for _ in range(0, n)]\n        d = 0\n        l = 0\n        r = n - 1\n        rs = []\n        while l <= r:\n            if x[l] <= d and x[r] <= d:\n                break\n            if x[l] <= d:\n                rs.append('R')\n                d = x[r]\n                r -= 1\n            elif x[r] <= d:\n                rs.append('L')\n                d = x[l]\n                l += 1\n            elif x[r] < x[l] or l == r:\n                rs.append('R')\n                d = x[r]\n                r -= 1\n            elif x[l] < x[r]:\n                rs.append('L')\n                d = x[l]\n                l += 1\n            else:\n                ll = l + 1\n                while x[ll] > x[ll - 1]:\n                    ll += 1\n                rr = r - 1\n                while x[rr] > x[rr + 1]:\n                    rr -= 1\n                if ll - l > r - rr:\n                    rs.append('L')\n                    d = x[l]\n                    l += 1\n                else:\n                    rs.append('R')\n                    d = x[r]\n                    r -= 1\n        print(len(rs))\n        print(''.join(rs))\n\n\ndef __starting_point():\n    Main().solve()\n\n__starting_point()"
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
