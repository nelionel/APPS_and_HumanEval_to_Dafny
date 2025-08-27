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
        _SRC = "import math\nfrom functools import reduce\nfrom sys import setrecursionlimit\nsetrecursionlimit(10**6)\n\ndef gcd(*numbers):\n  return reduce(math.gcd, numbers)\n\nn,x = map(int,input().split())\nxl = list(map(int,input().split()))\nxl = list(map(lambda y: abs(y-x), xl))\n\nans = -1\nif len(xl) == 1:\n    ans = xl[0]\nelse:\n    ans = gcd(*xl)\n\nprint(ans)"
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
