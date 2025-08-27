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
        _SRC = "import math as mt \nimport sys,string\ninput=sys.stdin.readline\nprint=sys.stdout.write\nimport random\nfrom collections import deque,defaultdict\nL=lambda : list(map(int,input().split()))\nLs=lambda : list(input().split())\nM=lambda : map(int,input().split())\nI=lambda :int(input())\nt=I()\nd=defaultdict(str)\nml=0\np=0\nfor _ in range(t):\n    s=input().split()\n    w=s[0]\n    x=list(map(int,s[1::]))\n    for i in range(1,len(x)):\n        r=d[x[i]-1]\n        if(len(r)<len(w)):\n            d[x[i]-1]=w\n    ml=max(ml,len(w)+x[-1]-1)\nans=\"a\"*ml\nans=list(ans)\n#print(d)\np=-1\nz=sorted(list(d.keys()))\nfor i in z:\n    if(i+len(d[i])>p):\n        if(i>=p):\n            for j in range(i,i+len(d[i])):\n                ans[j]=d[i][j-i]\n        else:\n            leave=p-i\n            f=max(i,p)\n            #print(ans,\"@\",d[i],p,d[i][leave::])\n            for j in range(leave,len(d[i])):\n                ans[f]=d[i][j]\n                f+=1\n            #print(ans,\"*\")\n        p=i+len(d[i])\n    \nfor i in ans:\n    print(i)\n        \n"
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
