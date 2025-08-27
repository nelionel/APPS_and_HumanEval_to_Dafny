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
        _SRC = "# coding: utf-8\nimport sys\nimport numpy as np\nfrom collections import Counter\n\nsr = lambda: sys.stdin.readline().rstrip()\nir = lambda: int(sr())\nlr = lambda: list(map(int, sr().split()))\n\nMOD = 10 ** 9 + 7\n# \u7d20\u56e0\u6570\u5206\u89e3\u3092\u3057\u3066\u3001\u305d\u308c\u305e\u308c\u306e\u56e0\u6570\u3092\u3069\u3053\u306b\u5165\u308c\u308b\u304b\n\ndef cmb(n, k):\n    if k < 0 or k > n: return 0\n    return fact[n] * fact_inv[k] % MOD * fact_inv[n-k] % MOD\n\ndef cumprod(arr, MOD):\n    L = len(arr); Lsq = int(L**.5+1)\n    arr = np.resize(arr, Lsq**2).reshape(Lsq, Lsq)\n    for n in range(1, Lsq):\n        arr[:, n] *= arr[:, n-1]; arr[:, n] %= MOD\n    for n in range(1, Lsq):\n        arr[n] *= arr[n-1, -1]; arr[n] %= MOD\n    return arr.ravel()[:L]\n\ndef make_fact(U, MOD):\n    x = np.arange(U, dtype=np.int64); x[0] = 1\n    fact = cumprod(x, MOD)\n    x = np.arange(U, 0, -1, dtype=np.int64); x[0] = pow(int(fact[-1]), MOD-2, MOD)\n    fact_inv = cumprod(x, MOD)[::-1]\n    return fact, fact_inv\n\nU = 10 ** 6  # \u968e\u4e57\u30c6\u30fc\u30d6\u30eb\u306e\u4e0a\u9650\nfact, fact_inv = make_fact(U, MOD)\n\ndef prime_factorize(n): # N\u306e\u7d20\u56e0\u6570\u5206\u89e3\n    A = []\n    while n % 2 == 0:\n        A.append(2); n //= 2\n    f = 3\n    while f * f <= n:\n        if n % f == 0:\n            A.append(f); n //= f\n        else:\n            f += 2\n    if n != 1:\n        A.append(n)\n    return A\n\nN, M = lr()\nprimes = prime_factorize(M)\ncounter = Counter(primes)\nanswer = 1\nfor v in list(counter.values()):\n    cases = cmb(N-1+v, v)\n    answer *= cases\n    answer %= MOD\n\nprint((answer % MOD))\n# np.int64\u3068int\u578b\u306e\u9055\u3044\u306b\u6ce8\u610f\n# 16\n"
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
