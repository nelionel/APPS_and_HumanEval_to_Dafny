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
        _SRC = "n, k = list(map(int, input().split()))\n\nMOD = 10**9+7\n\n\ndef fast_modinv(up_to, M):\n    ''' Fast modular inverses of 1..up_to   modulo M. '''\n    modinv = [-1 for _ in range(up_to + 1)]\n    modinv[1] = 1\n    for x in range(2, up_to + 1):\n        modinv[x] = (-(M//x) * modinv[M%x])%M\n    return modinv\n\nmaxn = 2*10**5 + 10\nmodinv = fast_modinv(maxn, MOD)\nfact, factinv = [1], [1]\nfor i in range(1, maxn):\n    fact.append(fact[-1]*i % MOD)\n    factinv.append(factinv[-1]*modinv[i] % MOD)\n\n\ndef Stirling(n, k):\n    '''The Stirling number of second kind (number of nonempty partitions). '''\n    if k > n:\n        return 0\n    result = 0\n    for j in range(k+1):\n        result += (-1 if (k-j)&1 else 1) * fact[k] * factinv[j] * factinv[k - j] * pow(j, n, MOD) % MOD\n        result %= MOD\n    result *= factinv[k]\n    return result % MOD\n\nW = sum(map(int, input().split())) % MOD\nprint((Stirling(n, k) + (n - 1) * Stirling(n - 1, k))* W % MOD)\n"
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
