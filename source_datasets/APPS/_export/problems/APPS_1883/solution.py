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
        _SRC = "import sys\ndef Z(s):\n    return int(s)-1\n\nn=int(sys.stdin.readline())\n\nHotels=[False]*(n)\n\nRep=[0]*(n+1)\nChains=[]\n\nType=list(map(int,sys.stdin.readline().split()))\nfor i in range(n):\n    if(Type[i]==1):\n        Hotels[i]=True\nA=list(map(Z,sys.stdin.readline().split()))\n\nfor item in A:\n    Rep[item]+=1\nfor i in range(n):\n    if(Hotels[i]):\n        Chains.append([i])\n        x=A[i]\n        if(x==-1):\n            continue\n        while(A[x]!=-1 and Rep[x]<=1):\n            Chains[-1].append(x)\n            x=A[x]\n        if(Rep[x]<=1):\n            Chains[-1].append(x)\n\n\n    \n        \nif(n==1):\n    print(1)\n    print(1)\nelse:\n        \n    X=max(Chains,key=len)\n\n\n\n    sys.stdout.write(str(len(X))+\"\\n\")\n    sys.stdout.write(str(X[-1]+1))\n\n    for i in range(len(X)-2,-1,-1):\n        sys.stdout.write(\" \"+str(X[i]+1))       \n        \n"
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
