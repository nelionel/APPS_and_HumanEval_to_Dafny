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
        _SRC = "#      \nimport    sys \n \ndef getIntList():\n    return list(map(int, input().split()))    \n \n\n\n \nN, = getIntList()\n\nzp = []\nfor i in range(N):\n    ax, ay, bx, by  = getIntList()\n    if ax>bx:\n        ax,bx = bx,ax\n        ay,by = by, ay\n    zp.append( (ax,ay, bx,by))\n  \nres = 0\ndef gcd(a,b): \n    if b==0:return a\n    return gcd(b, a%b)\nzgcd = []\nfor i in range(N):\n    ax, ay, bx, by = zp[i]\n    tx =  abs(bx-ax)\n    ty = abs(by - ay)\n \n    g = gcd(tx, ty)\n    res += g+1\n \n    zgcd .append(g)\n \n\"\"\"\nax + k1 dax = bx + k2 dbx\nay + k1 day = by + k2 dby\n\"\"\"\nfor i in range(N):\n    ax = zp[i][0]\n    dax = (zp[i][2] - ax) // zgcd[i]\n    ay = zp[i][1]\n    day = (zp[i][3] - ay) // zgcd[i]\n    cross = []\n    for j in range(i+1, N):\n        #dprint('node',i,j)\n        bx = zp[j][0]\n        dbx = (zp[j][2] - bx) // zgcd[j]\n        by = zp[j][1]\n        dby = (zp[j][3] - by) // zgcd[j]\n        #dprint(ax,dax,ay,day)\n        #dprint(bx,dbx,by,dby)\n        t1 = ax * day - ay * dax - bx * day + by * dax\n        t2 = dbx *day - dby * dax\n        \n        #dprint(t1,t2)\n        if t2==0:\n            continue\n        if t1%t2!=0:\n            continue\n        k2 = t1 // t2\n        if k2 <0 or k2 > zgcd[j]:\n            continue\n        if dax!=0:\n            t3 = k2*dbx + bx - ax\n            if t3%dax!=0:\n                continue\n            k1 = t3//dax\n        else:\n            t3 = k2* dby + by - ay\n            if t3%day !=0:\n                continue\n            k1 = t3//day\n        if k1<0 or k1 > zgcd[i]:\n            continue\n        #dprint(ax + k1 * dax, ay+k1 * day)\n        cross.append(k1)\n    if not cross: continue\n    cross.sort()\n \n    d = 1\n    for j in range(1, len(cross)):\n        if cross[j]!=cross[j-1]:\n            d+=1\n    res-=d\nprint(res)\n    \n\n\n\n"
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
