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
        _SRC = "def f(n, mod):\n    res = 0\n    n1 = 1\n    n2 = 2\n    k = 1\n    now = 0\n    while n >= k:\n        if now == 0:\n            now = 1\n            res = (res + n1 * k + (k * (k - 1))) % mod\n            n -= k\n            k *= 2\n            n1 = n1 + k\n        else:\n            now = 0\n            res = (res + n2 * k + (k * (k - 1))) % mod\n            n -= k\n            k *= 2\n            n2 = n2 + k\n    if n == 0:\n        return res\n    if now == 0:\n        return (res + n1 * n + (n * (n - 1))) % mod\n    return (res + n2 * n + (n * (n - 1))) % mod\n\nl, r = list(map(int, input().split()))\nmod = 10 ** 9 + 7\nprint((f(r, mod) - f(l - 1, mod)) % mod)\n"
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
