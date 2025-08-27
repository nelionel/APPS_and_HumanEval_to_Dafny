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
        _SRC = "import sys, collections\n\ndef gcd(a, b):\n    if b == 0: return a\n    return gcd(b, a % b)\n\ndef lcm(a, b):\n    return a // gcd(a, b) * b\n\ndef extgcd(a, b):\n    if b == 0: return 1, 0\n    x, y = extgcd(b, a % b)\n    return y, x - a // b * y\n\ndef prime_factor(n):\n    res = collections.defaultdict(int)\n\n    i = 2\n    while i * i <= n:\n        cnt = 0\n        while n % i == 0:\n            n //= i\n            cnt += 1\n        if cnt > 0: res[i] = cnt\n        i += 1\n    if n != 1: res[n] = 1\n\n    return res\n\ndef modinv(a, mod):\n    if a == 0: return -1\n    if gcd(a, mod) != 1: return -1\n    return extgcd(a, mod)[0] % mod\n\ndef normalize(a1, a2):\n    p1 = prime_factor(a1)\n    p2 = prime_factor(a2)\n\n    keys = list(set(p1.keys()) | set(p2.keys()))\n\n    r1 = 1\n    r2 = 1\n    for k in keys:\n        if p1[k] >= p2[k]:\n            r1 *= k ** p1[k]\n        else:\n            r2 *= k ** p2[k]\n    return r1, r2\n\ndef solve(a1, b1, a2, b2):\n    g = gcd(a1, a2)\n    if (b1 - b2) % g != 0: return -1\n\n    a1, a2 = normalize(a1, a2)\n    u = b1 % a1\n    inv = modinv(a1, a2)\n    v = (b2 - u) * inv % a2\n    return u + v * a1\n\ndef f(x0, T, v):\n    ok = 10 ** 36\n    ng = -1\n\n    while ok - ng > 1:\n        mid = (ok + ng) // 2\n\n        if x0 + T * mid >= v:\n            ok = mid\n        else:\n            ng = mid\n\n    return ok\n\na1, b1, a2, b2, L, R = map(int, input().split())\n\nT = lcm(a1, a2)\nx0 = solve(a1, b1, a2, b2)\n\nif x0 == -1:\n    print(0)\n    return\n\nx0 -= T * 10 ** 36\n\nok = 10 ** 60\nng = -1\n\nwhile ok - ng > 1:\n    mid = (ok + ng) // 2\n\n    val = x0 + T * mid\n    k = (val - b1) // a1\n    l = (val - b2) // a2\n    if k >= 0 and l >= 0:\n        ok = mid\n    else:\n        ng = mid\n\nx0 += ok * T\n\n# L <= x0 + kT < R + 1\nans = f(x0, T, R + 1) - f(x0, T, L)\n\nprint(ans)"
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
