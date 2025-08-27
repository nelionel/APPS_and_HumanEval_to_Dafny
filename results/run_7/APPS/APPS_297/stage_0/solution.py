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
        _SRC = "def gcd(a, b):\n    a, b = max(a, b), min(a, b)\n    while b:\n        a, b = b, a % b\n    return a\n\n\nn, m, k = list(map(int, input().split()))\n_n, _m = n, m\nn, k = n // gcd(n, k), k // gcd(n, k)\nm, k = m // gcd(m, k), k // gcd(m, k)\na = 2\na, k = a // gcd(a, k), k // gcd(a, k)\nif k != 1:\n    print(\"NO\")\nelif a * n <= _n:\n    print(\"YES\")\n    print(\"0 0\")\n    print(a * n, 0)\n    print(0, m)\nelif a * m <= _m:\n    print(\"YES\")\n    print(\"0 0\")\n    print(n, 0)\n    print(0, m * a)\nelse:\n    print(\"NO\")\n"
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
