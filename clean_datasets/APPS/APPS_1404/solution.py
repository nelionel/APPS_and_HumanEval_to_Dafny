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
        _SRC = "MOD = 998244353.0\nfloat_prec = 1801439850948198.4\nfloat_mod = lambda x: x if -float_prec < x < float_prec else x % MOD\n\nn = int(input())\na = [int(i) for i in input().split()]\n\nf0, f1 = [1.0] * 201, [0.0] * 201\nfor i in range(n):\n    nf0, nf1 = [0.0] * 201, [0.0] * 201\n    if a[i] == -1:\n        for j in range(200):\n            nf0[j + 1] = float_mod(nf0[j] + f0[j] + f1[j])\n            nf1[j + 1] = float_mod(nf1[j] - f0[j] + f0[j + 1] - f1[j] + f1[200])\n    else:\n        for j in range(200):\n            nf0[j + 1], nf1[j + 1] = nf0[j], nf1[j]\n            if j + 1 == a[i]:\n                nf0[j + 1] = float_mod(nf0[j] + f0[j] + f1[j])\n                nf1[j + 1] = float_mod(nf1[j] - f0[j] + f0[j + 1] - f1[j] + f1[200])\n    f0, f1 = nf0, nf1\n\nprint(int(f1[200] % MOD))\n"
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
