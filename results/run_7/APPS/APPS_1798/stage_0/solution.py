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
        _SRC = "import sys\n\ndef Is_arth(L):\n    D=L[1]-L[0]\n    p=L[1]\n    for i in range(2,len(L)):\n        if(L[i]-p!=D):\n            return False\n        p=L[i]\n    return True\n\nn=int(sys.stdin.readline())\n\nA=list(map(int,sys.stdin.readline().split()))\n\nT=[False]*(10**5+1)\nZ=[]\nfor i in range(10**5+1):\n    Z.append([])\n\nTaken=[]\nfor i in range(n):\n    Z[A[i]]+=[i]\n\n\nAns=\"\"\nNum=0\nfor i in range(10**5+1):\n    L=len(Z[i])\n    item=i\n    if(L==0):\n        continue\n    if(L==1):\n        Num+=1\n        Ans+=str(item)+\" 0\\n\"\n    elif(L==2):\n        Num+=1\n        Ans+=str(item)+\" \"+str(Z[item][1]-Z[item][0])+\"\\n\"\n    else:\n        if(Is_arth(Z[item])):\n            Num+=1\n            Ans+=str(item)+\" \"+str(Z[item][1]-Z[item][0])+\"\\n\"\nsys.stdout.write(str(Num)+\"\\n\")\nsys.stdout.write(Ans)\n"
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
