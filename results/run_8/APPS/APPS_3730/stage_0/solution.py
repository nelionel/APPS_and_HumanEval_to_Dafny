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
        _SRC = "n=int(input())\nvec=list(map(int,input().split()))\nal=[]\notrez=[]\nfor x in vec:\n    if len(al)==0:\n        al.append(x)\n    elif(x<=al[-1]):\n        otrez.append(al)\n        al=[x]\n    else:\n        al.append(x)\notrez.append(al)\nmaxx=0\nif(len(otrez)!=1):\n    for i in range(0,len(otrez)-1):\n        if(len(otrez[i])==1)or(len(otrez[i+1])==1):\n            maxot=len(otrez[i])+len(otrez[i+1])\n        elif (otrez[i+1][0]-otrez[i][-2])>1 or (otrez[i+1][1]-otrez[i][-1])>1:\n            maxot=len(otrez[i])+len(otrez[i+1])\n        else:\n            maxot=max([len(otrez[i]),len(otrez[i+1])])+1\n        if(maxot>maxx):\n            maxx=maxot\n    print(maxx)\nelse:\n    print(len(otrez[0]))"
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
