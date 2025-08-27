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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nb = sorted(a[::])\nfor i in range(n):\n    if b[i] == b[i+1]:\n        d = b[i]\n\nl, r = -1, -1\nfor i in range(n+1):\n    if l < 0:\n        if a[i] == d:\n            l = i\n    else:\n        if a[i] == d:\n            r = i\n\nf = [1 for _ in range(n+2)]\nf_inv = [1 for _ in range(n+2)]\nmod = 10 ** 9 + 7\nfor i in range(1, n+2):\n    f[i] = f[i-1] * i % mod\n    f_inv[i] = pow(f[i], mod-2, mod)\n\ndef comb(n, k):\n    return f[n] * f_inv[k] * f_inv[n-k] % mod\n\n\nfor k in range(1, n+2):\n    ans = 0\n\n    if k >= 2:\n        ans += comb(n-1, k-2)\n        ans %= mod\n\n    if n - 1 >= k:\n        ans += comb(n-1, k)\n        ans %= mod\n\n    if n >= k:\n        ans += 2 * comb(n-1, k-1)\n        ans %= mod\n\n    if n + l - r >= k - 1:\n        ans -= comb(n+l-r, k-1)\n        ans %= mod\n\n    print(ans)\n"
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
