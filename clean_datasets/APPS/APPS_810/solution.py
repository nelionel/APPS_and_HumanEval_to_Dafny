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
        _SRC = "ans = 0\nmod = 1000000007\na, b, n = list(map(int, input().split()))\ns = set()\nfor x in range(2, 1 << 8):\n    z = 0\n    while x > 1:\n        z = z * 10 + (a, b)[x & 1]\n        x >>= 1\n    s.add(z)\nf = [1] * (n + 1)\nfor i in range(1, n + 1):\n    f[i] = f[i - 1] * i % mod\nfor x in range(n + 1):\n    if x * a + (n - x) * b in s:\n        ans += pow(f[x] * f[n - x], mod - 2, mod)\n        ans %= mod\nprint(ans * f[n] % mod)\n"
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
