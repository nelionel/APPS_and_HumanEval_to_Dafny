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
        _SRC = "def gcd(a, b):\n    c = a % b\n    return gcd(b, c) if c else b\n\ns, a = 0, int(input())\nif a < 3: print(a)\nelse:\n    while a ** 3 > s:\n        b = a - 1\n        while a * b * b > s:\n            if gcd(a, b) == 1:\n                d = a * b\n                c = b - 1\n                while d * c > s:\n                    if gcd(c, d) == 1: s = d * c\n                    c -= 1\n            b -= 1\n        a -= 1\n    print(s)"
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
