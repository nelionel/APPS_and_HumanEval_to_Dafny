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
        _SRC = "import sys\nfrom math import *\n\ndef minp():\n\treturn sys.stdin.readline().strip()\n\ndef mint():\n\treturn int(minp())\n\ndef mints():\n\treturn map(int, minp().split())\n\ndef add(a,b):\n\treturn (a+b)%1000000007\n\ndef sub(a,b):\n\treturn (a+1000000007-b)%1000000007\n\ndef mul(a,b):\n\treturn (a*b)%1000000007\n\np = 102367\ns = list(map(int,minp()))\nt = list(map(ord,minp()))\nh = [0]*(len(t)+1)\npp = [1]*(len(t)+1)\nfor i in range(len(t)):\n\th[i+1] = add(mul(h[i], p), t[i])\n\tpp[i+1] = mul(pp[i], p)\n\ndef cmp(a, b, l):\n\tif a > b:\n\t\ta, b = b, a\n\th1 = sub(h[a+l], mul(h[a], pp[l]))\n\th2 = sub(h[b+l], mul(h[b], pp[l]))\n\treturn h2 == h1\n\nc = [0,0]\nidx = [-1,-1]\nfor i in range(len(s)):\n\tc[s[i]] += 1\n\tif idx[s[i]] < 0:\n\t\tidx[s[i]] = i\nMv = max(c)\nmv = min(c)\nMi = c.index(Mv)\nmi = (Mi^1)\nlt = len(t)\nsp = [0,0]\nres = 0\nfor k in range(1,lt//Mv+1):\n\tl = [0,0]\n\tx = (lt-k*Mv)//mv\n\tif x > 0 and x*mv + k*Mv == lt:\n\t\tl[Mi] = k\n\t\tl[mi] = x\n\t\tif idx[0] < idx[1]:\n\t\t\tsp[0] = 0\n\t\t\tsp[1] = idx[1]*l[0]\n\t\telse:\n\t\t\tsp[1] = 0\n\t\t\tsp[0] = idx[0]*l[1]\n\t\tok = True\n\t\tj = 0\n\t\tfor i in range(len(s)):\n\t\t\tif not cmp(sp[s[i]], j, l[s[i]]):\n\t\t\t\tok = False\n\t\t\t\tbreak\n\t\t\tj += l[s[i]]\n\t\tif l[0] == l[1] and cmp(sp[0], sp[1], l[0]):\n\t\t\tok = False\n\t\tif ok:\n\t\t\tres += 1\nprint(res)"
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
