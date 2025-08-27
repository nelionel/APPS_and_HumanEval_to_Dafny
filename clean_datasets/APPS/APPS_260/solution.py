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
        _SRC = "def nck(n, k, cache = {}):\n    if k > n or k < 0: return 0\n    if k == 0 or k == n: return 1\n    if k*2 > n: k = n-k\n    if (n, k) in cache: return cache[(n, k)]\n\n    z = cache[(n, k)] = nck(n-1, k-1) + nck(n-1, k)\n    return z\n\ndef bits(n):\n    b = 0\n    while n:\n        if n&1: b += 1\n        n >>= 1\n    return b\n\ndef count(n, k):\n    z, b, c = 0, 63, 0\n    for b in reversed(range(64)):\n        if (n>>b)&1:\n            z += nck(b, k-c)\n            c += 1\n        if not k: break\n    return z + (bits(n) == k)\n\ndef solve(m, k):\n    lo, hi = 1, 10**18\n    while lo < hi:\n        mi = (lo+hi)//2\n        if count(2*mi, k) - count(mi, k) < m:\n            lo = mi+1\n        else:\n            hi = mi\n    return hi\n\nm, k = [int(x) for x in input().split()]\nprint(solve(m, k))"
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
