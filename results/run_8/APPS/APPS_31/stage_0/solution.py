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
        _SRC = "import sys\nmod = 10 ** 6 + 3\n\nn, k = list(map(int, input().split()))\n\nif n < 100:\n    if 2 ** n < k:\n        print(1, 1)\n        return\n\ndef factor(n, p):\n    if n < p: return 0\n    return n // p + factor(n // p, p)\n\ndef inv(n):\n    return pow(n, mod - 2, mod)\n\n# 2^nk - P(2^n,k) / 2^nk\n\ntwo = inv(pow(2, n + factor(k - 1, 2), mod))\n\nv = 1\n\nif k >= mod:\n    v = 0\nelse:\n    N = pow(2, n, mod)\n    for i in range(k):\n        v = v * (N - i) % mod\n\nA = (pow(2, n * k, mod) - v) * two % mod\nB = pow(2, n * k, mod) * two % mod\n\nprint(A, B)\n"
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
