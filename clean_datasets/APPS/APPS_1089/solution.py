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
        _SRC = "mod = 10 ** 9 + 7\nMAX = 2 * 10 ** 5\n\nfact = [1] * (MAX + 1)\nfor i in range(1, MAX + 1):\n    fact[i] = (fact[i-1] * i) % mod\n\ninv = [1] * (MAX + 1)\nfor i in range(2, MAX + 1):\n    inv[i] = inv[mod % i] * (mod - mod // i) % mod\n\nfact_inv = [1] * (MAX + 1)\nfor i in range(1, MAX + 1):\n    fact_inv[i] = fact_inv[i-1] * inv[i] % mod\n\n\ndef comb(n, k):\n    if n < k:\n        return 0\n    return fact[n] * fact_inv[n-k] * fact_inv[k] % mod\n\n\nn, m, k = list(map(int, input().split()))\n\nans = 0\ncmb = comb(m * n - 2, k - 2)\nfor i in range(1, m):\n    ans += i * (m - i) * n * n * cmb\n    ans %= mod\n\nfor i in range(1, n):\n    ans += i * m * m * (n - i) * cmb\n    ans %= mod\n\nprint(ans)\n"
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
