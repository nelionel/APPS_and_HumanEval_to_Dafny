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
        _SRC = "import math\nimport operator as op\n\nfrom functools import reduce\n\nfrom operator import mul    # or mul=lambda x,y:x*y\nfrom fractions import Fraction\n\ndef nCk(n,k): \n  return int( reduce(mul, (Fraction(n-i, i+1) for i in range(k)), 1) )\n\n\ndef ncr(n, r):\n    r = min(r, n-r)\n    if r == 0: return 1\n    numer = reduce(op.mul, list(range(n, n-r, -1)))\n    denom = reduce(op.mul, list(range(1, r+1)))\n    return numer//denom\n\ndef modPow(a, x, p):\n    #calculates a^x mod p in logarithmic time.\n    res = 1\n    while(x > 0):\n        if( x % 2 != 0):\n            res = (res * a) % p\n            \n        a = (a * a) % p\n        x = int(x/2)\n    return res\n\ndef modInverse(a, p):\n    #calculates the modular multiplicative of a mod m.\n    #(assuming p is prime).\n    return modPow(a, p-2, p)\n\ndef modBinomial(n, k, p):\n    #calculates C(n,k) mod p (assuming p is prime).\n\n    # n * (n-1) * ... * (n-k+1)\n    numerator = 1 \n    for i in range(k):\n        numerator = (numerator * (n-i) ) % p\n\n    denominator = 1\n    for i in range(1, k+1):\n        denominator = (denominator * i) % p\n\n    # numerator / denominator mod p.\n    return ( numerator* modInverse(denominator,p) ) % p\n\n\nn, c = input().split()\nn = int(n)\nc = int(c)\n\n#test = [0 for x in range (n+1)]\n#test[1] = c\n\n#for i in range(2, n+1):\n#    test[i] = (test[i-1] + modBinomial((i+c-1),i, 1000003))%1000003\n\n#ans = solve(n, c)\n#ans =test[n]\nans = modBinomial((c+n),c,1000003) - 1\nprint(int(ans))\n"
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
