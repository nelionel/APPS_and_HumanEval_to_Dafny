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
        _SRC = "from math import ceil, floor\nQ = int(input())\nfor _ in range(Q):\n    a, b, m = map(int, input().split())\n    if b - a == 0:\n        print(1, a)\n        continue\n    if b - a <= m:\n        print(2, a, b)\n        continue\n    x = max(0, ceil(b/(a+m)) - 1)\n    y = max(0, floor(b/(a+1)))\n    if x.bit_length() < y.bit_length():\n        h = y.bit_length()\n        t = b - a*2**(h-1)\n        M = [t//(2**(h-1))]*h\n        t %= 2**(h-1)\n        for i in range(h-1):\n            j = h - 2 - i\n            if 2**j & t:\n                M[i] += 1\n        sumi = a\n        ans = [a] + [0]*h\n        assert all(m > 0 for m in M), ''\n        for i in range(1, h+1):\n            ans[i] = sumi + M[i-1]\n            sumi += ans[i]\n        if len(ans) > 50:\n            print(-1)\n        else:\n            print(len(ans), *ans)\n    else:\n        print(-1)"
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
