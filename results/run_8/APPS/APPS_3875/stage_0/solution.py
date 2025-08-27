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
        _SRC = "SIZE=10; MOD=10**9+7 #998244353 #\u3053\u3053\u3092\u5909\u66f4\u3059\u308b\ninv = [0]*SIZE\ninv[1] = 1\nfor i in range(2,SIZE):\n    inv[i] = MOD - (MOD//i)*inv[MOD%i]%MOD\n\ndef solve(a):\n    n = len(a)\n    for i in range(n-2,-1,-1):\n        if a[i] > a[i+1]: a[i] = a[i+1]\n    if a[0] < 0: return 0\n    A = a[-1]+1\n    res = [[0,0,1]]\n    for ai in a:\n        val = 0\n        for r in res:\n            bi,ki,ti = r\n            val += ti\n            r[1] += 1\n            r[2] = r[2]*(A-bi+ki+1)%MOD*inv[ki+1]%MOD\n        res.append([ai+1,1,-val%MOD*(A-ai)%MOD])\n    return sum(r[2] for r in res)%MOD\n\nfrom bisect import bisect_left\ndef LIS(a):\n    n = len(a)\n    dp = [n+1]*n\n    for i in a:\n        dp[bisect_left(dp,i)] = i\n    return bisect_left(dp,n+1)\n\nfrom itertools import permutations\nn = int(input())\n*a, = map(int, input().split())\nans = 0\nfor x in permutations(range(n)):\n    b = [a[i]-1 for i in x]\n    offset = 0\n    for i in range(n):\n        b[i] -= offset\n        if i+1<n and x[i] < x[i+1]:\n            offset += 1\n    ans += LIS(x)*solve(b)\n    ans %= MOD\n\nc = 1\nfor i in a:\n    c *= i\n    c %= MOD\nans *= pow(c,MOD-2,MOD)\nprint(ans%MOD)"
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
