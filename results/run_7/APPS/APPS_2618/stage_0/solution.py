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
        _SRC = "from math import gcd\n\n\ndef lcm(a, b): return a * b // gcd(a, b)\n\n\nfor _ in range(int(input())):\n    n = int(input())\n    P = list(map(int, input().split()))\n    x, a = map(int, input().split())\n    y, b = map(int, input().split())\n    k = int(input())\n    P.sort(reverse=True)\n    l = 0\n    r = n + 1\n    while r - l > 1:\n        m = (l + r) // 2\n        g1 = m // lcm(a, b)\n        g2 = m // a - g1\n        g3 = m // b - g1\n        cnt = 0\n        for i in range(g1):\n            cnt += (x + y) * P[i] // 100\n        if x > y:\n            for i in range(g1, g1 + g2):\n                cnt += x * P[i] // 100\n            for i in range(g1 + g2, g1 + g2 + g3):\n                cnt += y * P[i] // 100\n        else:\n            for i in range(g1, g1 + g3):\n                cnt += y * P[i] // 100\n            for i in range(g1 + g3, g1 + g2 + g3):\n                cnt += x * P[i] // 100\n        if cnt >= k:\n            r = m\n        else:\n            l = m\n    if l == n:\n        print(-1)\n    else:\n        print(l + 1)"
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
