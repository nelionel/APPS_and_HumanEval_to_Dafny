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
        _SRC = "#     Codeforces Round #489 (Div. 2)\nimport collections\nfrom functools import cmp_to_key\n#key=cmp_to_key(lambda x,y: 1 if x not in y else -1 )\n\nimport sys\ndef getIntList():\n    return list(map(int, input().split()))    \nimport bisect\n \n            \ndef getfactor(t):\n    r = {}\n    for x in range(2,100000):\n        while t%x ==0:\n            t = t//x\n            if x not in r: r[x] = 1\n            else:\n                r[x] +=1\n    if t> 1:\n        r[t] = 1\n    return r\n\nL,R,X,Y = getIntList()\n\naf = getfactor(X)\nbf = getfactor(Y)\n#print(af,bf)\n\nbase = X\nres = set()\nif X==Y :\n    res.add( (X,Y))\nfor x in af:\n    if x not in bf or af[x] > bf[x]:\n        print(0)\n        return\n    bf[x] -= af[x]\n    \nz = [x for x in bf if bf[x] >0 ]\nn = len(z)\n\ndef search(a,b, d):\n    if d == n:\n        res.add((a,b))\n        return\n    nt = z[d] ** bf[z[d]]\n    search ( a * nt, b, d+1)\n    search ( a , b* nt, d+1)\nsearch(base,base,0)\n\nr = 0\nfor x in res:\n    if x[0] >=L and x[0] <=R and x[1] >=L and x[1] <=R: r+=1\nprint(r)\n"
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
