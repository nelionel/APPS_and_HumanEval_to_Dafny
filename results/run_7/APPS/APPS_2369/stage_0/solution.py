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
        _SRC = "def prepare(n, MOD):\n \n    # 1! - n! \u306e\u8a08\u7b97\n    f = 1\n    factorials = [1]  # 0!\u306e\u5206\n    for m in range(1, n + 1):\n        f *= m\n        f %= MOD\n        factorials.append(f)\n    # n!^-1 \u306e\u8a08\u7b97\n    inv = pow(f, MOD - 2, MOD)\n    # n!^-1 - 1!^-1 \u306e\u8a08\u7b97\n    invs = [1] * (n + 1)\n    invs[n] = inv\n    for m in range(n, 1, -1):\n        inv *= m\n        inv %= MOD\n        invs[m - 1] = inv\n     \n    return factorials, invs\n\n\nMOD = 10**9 + 7\nf, inv = prepare(10**5+100, MOD)\n\nn, k = map(int,input().split())\na = list(map(int,input().split()))\n\na.sort(reverse=True)\n\np = 0\nm = 0\nfor i in range(n):\n    if n - i >= k:\n        cn = n - i - 1\n        ck = k - 1\n        if cn >= ck:\n            combi = f[cn] * inv[ck] % MOD * inv[cn - ck] % MOD\n            if a[i] >= 0:        \n                p += (a[i] * combi) % MOD\n            else:\n                p += (a[i] * combi) % -MOD\n            if p >= 0:\n                p %= MOD\n            else:\n                p %= -MOD\n    if i >= k - 1:\n        cn = i\n        ck = k - 1\n        if cn >= ck:\n            combi = f[cn] * inv[ck] % MOD * inv[cn - ck] % MOD\n            if a[i] >= 0:        \n                m += (a[i] * combi) % MOD\n            else:\n                m += (a[i] * combi) % -MOD\n            if m >= 0:\n                m %= MOD\n            else:\n                m %= -MOD\n        \nprint((p - m)%MOD)"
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
