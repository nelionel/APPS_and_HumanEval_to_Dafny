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
        _SRC = "import sys\ndef countR(ip):\n    c=0\n    for i in ip:\n        if(i=='R'):\n            c+=1\n    return c\n    \ndef countB(ip):\n    c=0\n    for i in ip:\n        if(i=='B'):\n            c+=1\n    return c\n    \ndef countG(ip):\n    c=0\n    for i in ip:\n        if(i=='G'):\n            c+=1\n    return c\n# sys.stdin.readline()\nt=int(sys.stdin.readline())\nx='RGB'*680\ny='GBR'*680\nz='BRG'*680\nfor i in range(t):\n    n,k=list(map(int,sys.stdin.readline().strip().split()))\n    a=sys.stdin.readline().strip()\n    xk=x[:k]\n    yk=y[:k]\n    zk=z[:k]\n    # print(k,xk,zk)\n    # xc=[]\n    # yc=[]\n    # zc=[]\n    # xc.append(countR(xk))\n    # xc.append(countG(xk))\n    # xc.append(countB(xk))\n   \n    # yc.append(countR(yk))\n    # yc.append(countG(yk))\n    # yc.append(countB(yk))\n    \n    # zc.append(countR(zk))\n    # zc.append(countG(zk))\n    # zc.append(countB(zk))\n    op=2001\n    for j in range(n-k+1):\n        b=a[j:j+k]\n        # print(len(b),xc,zc)\n        # bc=[]\n        \n        # bc.append(countR(b))\n        # bc.append(countG(b))\n        # bc.append(countB(b))\n        xd=0\n        yd=0\n        zd=0\n        # print(a,b,xc,yc,zc,bc)\n        for jj in range(len(b)):\n            if(b[jj]!=xk[jj]):\n                xd+=1\n            if(b[jj]!=yk[jj]):\n                yd+=1\n            if(b[jj]!=zk[jj]):\n                zd+=1\n         # print(a,b,xd,yd,zd,z)\n        op=min(op,xd,yd,zd)\n    print(op)\n"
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
