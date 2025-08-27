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
        _SRC = "from math import gcd\na, b = list(map(int, input().split()))\nif b < a:\n    a, b = b, a\nif a == b:\n    print(0)\n    return\nc = b - a\ni = 1\nans = a * b // gcd(a, b)\n\ndef get(x):\n    A = (a + x - 1) // x * x\n    B = A - a + b\n    return A * B // gcd(A, B), A\n\nr = 0\nwhile i * i <= c:\n    if c % i == 0:\n        A, AA = get(i)\n        B, BB = get(c // i)\n        if A < ans:\n            ans = A\n            r = AA - a\n        if B < ans:\n            ans = B\n            r = BB - a\n        if A == ans:\n            r = min(r, AA - a)\n        if B == ans:\n            r = min(r, BB - a)\n    i += 1\nprint(r)\n"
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
