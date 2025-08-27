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
        _SRC = "from math import *\n\nc=int(input())\nx=[0]*c\ny=[0]*c\nvu=[False]*c\nfor i in range(c):\n    x[i],y[i]=[int(s) for s in input().split()]\nprix=[int(s) for s in input().split()]\nfil=[int(s) for s in input().split()]\nanc=[-1]*c\npmin=prix.copy()\nv=0\npl=[]\ne=0\nppl=[]\ntot=0\nfor i in range(c):\n    pmina=100000000000000000000000\n    for j in range(c):\n        if (not vu[j]) and pmin[j]<pmina:\n            pmini=j\n            pmina=pmin[j]\n    vu[pmini]=True\n    tot+=pmina\n    if anc[pmini]==-1:\n        v+=1\n        pl.append(str(pmini+1))\n    else:\n        e+=1\n        ppl.append([str(pmini+1),str(anc[pmini]+1)])\n    for j in range(c):\n        if (abs(x[pmini]-x[j])+abs(y[pmini]-y[j]))*(fil[pmini]+fil[j])<pmin[j]:\n            pmin[j]=(abs(x[pmini]-x[j])+abs(y[pmini]-y[j]))*(fil[pmini]+fil[j])\n            anc[j]=pmini\nprint(tot)\nprint(v)\nprint(\" \".join(pl))\nprint(e)\nfor i in ppl:\n    print(\" \".join(i))"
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
