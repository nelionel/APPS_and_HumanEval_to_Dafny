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
        _SRC = "from math import *\n# stores counterclockwise angle between vector (1,0) and each vector in a\na = []\nn = int(input())\nfor i in range(n):\n    x,y = list(map(int,input().split()))\n    # calculate counterclockwise angle between (1,0) and this vector\n    t = acos(x/sqrt(x**2+y**2))\n    a.append((i+1,[2*pi-t,t][y>=0],x,y))\ncmp = lambda x:x[1]\na = sorted(a,key=cmp)\n# construct pairs for adjacent vectors\nb = []\nfor i in range(n):\n    i1,i2 = a[i][0],a[(i+1)%n][0]\n    x1,y1 = a[i][2:]\n    x2,y2 = a[(i+1)%n][2:]\n    inner_prod = x1*x2 + y1*y2\n    inner_prod *= abs(inner_prod)\n    norm_prod = ((x1**2+y1**2)*(x2**2+y2**2))\n    b.append((i1,i2,inner_prod,norm_prod))\n# find the nearest vector\nbetter = lambda p1,p2: p1[2]*p2[3]>p2[2]*p1[3]\nans = b[-1]\nfor i in range(n):\n    if better(b[i],ans):\n        ans = b[i]\nprint(ans[0],ans[1])\n"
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
