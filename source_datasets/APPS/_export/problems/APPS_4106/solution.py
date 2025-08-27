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
        _SRC = "import sys\nfrom math import *\n\ndef minp():\n\treturn sys.stdin.readline().strip()\n\ndef mint():\n\treturn int(minp())\n\ndef mints():\n\treturn map(int, minp().split())\n\nn, k, x = mints()\na = list(mints())\nd = [None]*(n+1)\np = [None]*(n+1)\nfor i in range(0,k):\n\td[i] = a[i]\nfor xx in range(2,x+1):\n\td,p = p,d\n\tfor nn in range(n):\n\t\tm = None\n\t\tfor i in range(max(0,nn-k),nn):\n\t\t\tif p[i] != None:\n\t\t\t\tif m == None:\n\t\t\t\t\tm = p[i]\n\t\t\t\telse:\n\t\t\t\t\tm = max(m, p[i])\n\t\tif m != None:\n\t\t\td[nn] = m + a[nn]\n\t\telse:\n\t\t\td[nn] = None\nm = -1\nfor i in range(n-k,n):\n\tif d[i] != None:\n\t\tm = max(m, d[i])\nprint(m)"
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
