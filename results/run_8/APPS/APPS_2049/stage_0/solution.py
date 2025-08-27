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
        _SRC = "import sys\nn,m=list(map(int,sys.stdin.readline().split()))\nM=[m]\nA=list(map(int,sys.stdin.readline().split()))\nL=[0]*n\ninc=False\ndec=False\ndef ALLYes():\n    Ans=\"\"\n    for i in range(M[0]):\n        Ans+=\"Yes\\n\"\n    sys.stdout.write(Ans)\n    return\nfor i in range(1,n):\n    if(A[i]>A[i-1]):\n        L[i]=1\n        inc=True\n    elif(A[i]==A[i-1]):\n        L[i]=0\n    else:\n        L[i]=-1\n        dec=True\nif(inc==False or dec==False):\n    ALLYes()\nelse:\n    neg=L.index(-1)\n    pos=L.index(1)\n    First=[-1]*n\n    for i in range(2,n):\n        if(L[i]==0):\n            x=max(neg,pos)\n            if(x<=i):\n                First[i]=x\n            elif(min(neg,pos)<=i):\n                First[i]=min(neg,pos)\n            else:\n                First[i]=-1\n        if(L[i]==1):\n            if(neg>i):\n                First[i]=-1\n            else:\n                First[i]=neg\n            pos=i\n        if(L[i]==-1):\n            if(pos>i):\n                First[i]=-1\n            else:\n                First[i]=pos\n            neg=i\n    Ans=\"\"\n    for i in range(m):\n        l,r=list(map(int,sys.stdin.readline().split()))\n        r-=1\n        if(r-l<1):\n            Ans+=\"Yes\\n\"\n            continue\n        if(L[r]==0):\n            r=First[r]\n            if(r<1):\n                Ans+=\"Yes\\n\"\n                continue\n        if(L[r]==1):\n            r=First[r]\n            if(r<l):\n                Ans+=\"Yes\\n\"\n                continue\n            else:\n                Ans+=\"No\\n\"\n                continue\n        elif(L[r]==-1):\n            r=First[r]\n            if(r<l):\n                Ans+=\"Yes\\n\"\n                continue\n            r=First[r]\n            if(r<l):\n                Ans+=\"Yes\\n\"\n                continue\n            else:\n                Ans+=\"No\\n\"\n                continue\n    sys.stdout.write(Ans)\n    \n    \n"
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
