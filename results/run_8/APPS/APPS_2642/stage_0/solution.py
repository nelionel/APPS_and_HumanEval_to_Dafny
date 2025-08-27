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
        _SRC = "#\u5199\u7d4c\n#https://atcoder.jp/contests/abc168/submissions/13414936\nfrom math import gcd\nfrom collections import Counter\nmod = 10**9 + 7\nN,*AB = map(int,open(0).read().split())\n\ndef std(a,b):\n    \"\"\"\n    a,b\u3092\u65e2\u7d04\u306b\u3059\u308b\n    \"\"\"\n    if a == 0:\n        return(0,int(b!=0))\n    g = gcd(a,b)\n    a,b = a// g, b//g\n    return(a,b) if a > 0 else (-a,-b)\n\nC = Counter(std(a, b) for a, b in zip(*[iter(AB)] * 2))\ndef resolve():\n    ans = 1\n    cnt = 0\n    for (a,b), v in C.items():\n        if b > 0:\n            if (b,-a) in C:\n                ans *= -1 + pow(2,v,mod) + pow(2,C[(b,-a)], mod) #\u4ef2\u306e\u60aa\u3044\u7d44\u307f\u5408\u308f\u305b\u304c\u4e00\u7dd2\u306b\u5165\u3089\u306a\u3044\u3088\u3046\u306b\uff0c\u5225\u3005\u306b\u5165\u308c\u308b\u304b\u5165\u308c\u306a\u3044\u304b\u3092\u5224\u5b9a \u7a7a\u96c6\u5408\u306f\u5171\u901a\u3057\u3066\u3044\u308b\u306e\u3067\u5f15\u304f\n                ans %= mod\n            else:\n                cnt += v\n        elif (-b,a) not in C:\n            cnt += v\n    ans *= pow(2,cnt,mod)\n    ans += C[(0,0)] - 1\n    print(ans%mod)\nresolve()"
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
