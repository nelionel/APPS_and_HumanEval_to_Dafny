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
        _SRC = "def gcd(a,b):\n    if b == 0:\n        return a\n    return gcd(b,a%b)\ndef inpl(): return [int(i) for i in input().split()]\nfrom collections import defaultdict\nH = defaultdict(lambda: 0)\nN = int(input())\ndot = [()]*N\nmod = 998244353\nfor i in range(N):\n    x, y = inpl()\n    dot[i] = (x, y)\nfor i in range(N):\n    for j in range(i+1,N):\n        x1, y1 = dot[i]\n        x2, y2 = dot[j]\n        A = y1 - y2\n        B = x2 - x1\n        C = y1*x2 - x1*y2\n        if A < 0:\n            A *= -1\n            B *= -1\n            C *= -1\n        gcdabc = gcd(gcd(A,B), C)\n        A //= gcdabc\n        B //= gcdabc\n        C //= gcdabc\n        H[(A, B, C)] += 1\nans = (2**N - N - 1 )%mod\nfor i in H.values():\n    i = int((1+(1+8*i)**(1/2))/2)\n    ans -= (2**i - i - 1)%mod\nprint(ans%mod)"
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
