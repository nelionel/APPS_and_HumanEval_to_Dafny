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
        _SRC = "import sys\nfrom math import *\n\ndef minp():\n\treturn sys.stdin.readline().strip()\n\ndef mint():\n\treturn int(minp())\n\ndef mints():\n\treturn map(int, minp().split())\n\ndef add(a,b):\n\treturn (a+b)%1000000007\n\ndef mul(a,b):\n\treturn (a*b)%1000000007\n\ndef sub(a,b):\n\treturn (a-b+1000000007)%1000000007\n\ndef qpow(a, b):\n\tr = 1\n\tk = a\n\tfor i in range(17):\n\t\tif b & (1<<i):\n\t\t\tr = mul(r, k)\n\t\tk = mul(k, k)\n\treturn r\n\nn, q = mints()\na = list(minp())\nc = [0]*(n+1)\nfor i in range(n):\n\tc[i+1] = c[i] + int(a[i])\nfor i in range(q):\n\tl, r = mints()\n\tk = (r-l+1)\n\to = c[r]-c[l-1]\n\tz = sub(qpow(2,o),1)\n\tprint(mul(z,qpow(2,k-o)))"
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
