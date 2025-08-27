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
        _SRC = "n=int(input())\nl=[int(c) for c in input().split()]\nll=[]\nres=[]\nhead=0\ndia=0\nfor i in range(1,n):\n    if l[i]==1:\n        l[i]=0\n        ll.append(i)\n    else:\n        res.append((head+1,i+1))\n        l[head]-=1\n        dia+=1\n        head=i\n        l[head]-=1\nif l[head]>0 and len(ll)>0:\n    res.append((ll[0]+1,head+1))\n    l[head]-=1\n    del(ll[0])\n    dia+=1\nif l[0]>0 and len(ll)>0:\n    res.append((ll[0]+1,1))\n    l[0]-=1\n    del(ll[0])\n    dia+=1\nfor i in ll:\n    for j in range(n):\n        if l[j]>0:\n            res.append((j+1,i+1))\n            l[j]-=1\n            break\nif len(res)<n-1:\n    print(\"NO\")\nelse:\n    print(\"YES \"+str(dia))\n    print(n-1)\n    for p in res:\n        print(p[0],end =\" \")\n        print(p[1])"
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
