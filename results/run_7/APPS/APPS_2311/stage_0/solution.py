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
        _SRC = "from collections import Counter\nfrom itertools import product\nn,m,k = map(int,input().split())\na = list(map(int,input().split()))\nb = list(map(int,input().split()))\na1 = [0]\nb1 = [0]\nfor i in range(n):\n  if a[i] == 1:\n    a1[-1] += 1\n  elif a1[-1] != 0:\n    a1.append(0)\nfor i in range(m):\n  if b[i] == 1:\n    b1[-1] += 1\n  elif b1[-1] != 0:\n    b1.append(0)\npr = []\nfor i in range(1,int(k**0.5)+1):\n  if k%i == 0 and k//i <= 40000:\n    pr.append((i,k//i))\n    if i != k//i:\n      pr.append((k//i,i))\nca = Counter(a1)\ncb = Counter(b1)\nans = 0\nfor i,j in product(ca.items(),cb.items()):\n  for x,y in pr:\n    if i[0] >= x and j[0] >= y:\n      ans += i[1]*j[1]*(i[0]-x+1)*(j[0]-y+1)\nprint(ans)"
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
