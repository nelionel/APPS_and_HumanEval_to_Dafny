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
        _SRC = "def gcd(a, b):\n    while b:\n        a, b = b, a%b\n    return a\n\ndef gcda(a):\n    ans = a[0]\n    for i in range(1, len(a)):\n        ans = gcd(a[i], ans)\n    return ans\n\nn = int(input())\na = list(map(int, input().split()))\nif 1 in a:\n    print(sum([1 for i in a if i != 1]))\n    return\n    \nif gcda(a) != 1:\n    print(-1)\n    return\n\nmr=n+1\nfor i in range(n):\n    g = a[i]\n    for j in range(i+1, n):\n        g = gcd(g, a[j])\n        if g == 1:\n            mr = min(mr, j-i)\n            break\n            \nprint(mr + n - 1)    "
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
