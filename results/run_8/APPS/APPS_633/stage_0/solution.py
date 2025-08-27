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
        _SRC = "from math import *\nn, m = list(map(int, input().split()))\nif m < n - 1:\n    print('Impossible')\n    return\nr = [(i + 1, i + 2) for i in range(n - 1)]\nk = n - 1\nif k >= m:\n    print('Possible')\n    for x in r:\n        print(*x)\n    return\nfor i in range(1, n + 1):\n    for j in range(i + 2, n + 1):\n        if gcd(i, j) == 1:\n            r.append((i, j))\n            k += 1\n        if k >= m:\n            print('Possible')\n            for x in r:\n                print(*x)\n            return\nprint('Impossible')\n"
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
