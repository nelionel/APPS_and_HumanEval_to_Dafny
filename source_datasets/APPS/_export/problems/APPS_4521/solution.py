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
        _SRC = "\ndef bitadd(a,w,bit):\n \n    x = a\n    while x <= (len(bit)-1):\n        bit[x] += w\n        x += x & (-1 * x)\n \ndef bitsum(a,bit):\n \n    ret = 0\n    x = a\n    while x > 0:\n        ret += bit[x]\n        x -= x & (-1 * x)\n    return ret\n\n\nn = int(input())\n\nx = list(map(int,input().split()))\nv = list(map(int,input().split()))\n\nvlis = []\nfor i in v:\n    vlis.append(i)\nvlis.sort()\nvdic = {}\n\nfor i in range(n):\n    vdic[vlis[i]] = i+1\n#print (vdic)\n\n\n\nxv = []\nfor i in range(n):\n    xv.append([x[i],v[i]])\nxv.sort()\n\nans = 0\nBIT = [0] * (n+1)\nBIT2 = [0] * (n+1)\nfor i in range(n):\n\n    x,v = xv[i]\n\n    ans += x * bitsum(vdic[v],BIT2) - bitsum(vdic[v],BIT)\n    bitadd(vdic[v] , x , BIT)\n    bitadd(vdic[v] , 1 , BIT2)\n\nprint (ans)"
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
