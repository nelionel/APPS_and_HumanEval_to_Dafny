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
        _SRC = "from  math import gcd\nn = int(input())\na=  list(map(int, input().split()))\nk  = 0\nfor i in range(n):\n    k = gcd(a[i], k)\n\nans = 0\n\ndef fact(n):\n    nonlocal ans\n    d = 1\n    while d* d <= n:\n        if n % d == 0:\n            ans += 1\n            if n // d != d:\n                ans += 1\n        d += 1\nfact(k)\nprint(ans)"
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
