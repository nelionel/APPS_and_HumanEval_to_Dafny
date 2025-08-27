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
        _SRC = "from collections import defaultdict\nm = 1000000007\n\nf = [0] * 15001\nf[0] = 1\nfor i in range(1, 15001): f[i] = (f[i - 1] * i) % m\n\ndef c(n, k): return (f[n] * pow((f[k] * f[n - k]) % m, m - 2, m)) % m\ndef prime(n):\n    m = int(n ** 0.5) + 1\n    t = [1] * (n + 1)\n    for i in range(3, m):\n        if t[i]: t[i * i :: 2 * i] = [0] * ((n - i * i) // (2 * i) + 1)\n    return [2] + [i for i in range(3, n + 1, 2) if t[i]]\n\np = prime(31650)\ns = defaultdict(int)\n\ndef g(n):\n    for j in p:\n        while n % j == 0:\n            n //= j\n            s[j] += 1\n        if j * j > n:\n            s[n] += 1\n            break\n\nn = int(input()) - 1\na = list(map(int, input().split()))\n\nfor i in a: g(i)\nif 1 in s: s.pop(1)\n\nd = 1\nfor k in list(s.values()): d = (d * c(k + n, n)) % m\nprint(d)\n"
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
