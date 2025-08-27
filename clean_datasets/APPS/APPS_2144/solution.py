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
        _SRC = "from math import gcd\n\ndef Fenjie(n):\n    k = {}\n    if (n == 1):\n        return {}\n    a = 2\n    while (n >= 2):\n        if (a*a > n):\n            if (n in k):\n                k[n] += 1\n            else:\n                k[n] = 1\n            break\n        b = n%a\n        if (b == 0):\n            if (a in k):\n                k[a] += 1\n            else:\n                k[a] = 1\n            n = n//a\n        else:\n            a += 1\n    return k\n\ndef Euler(n):\n    if (n == 1):\n        return 1\n    k = Fenjie(n)\n    m = n\n    for i in k:\n        m = m // i * (i-1)\n    return m\n\nt = int(input())\nfor _ in range(t):\n    a, b = list(map(int, input().split()))\n    b = b//gcd(a,b)\n    print(Euler(b))\n"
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
