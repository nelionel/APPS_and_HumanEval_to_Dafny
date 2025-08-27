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
        _SRC = "n=int(input())\nval=list(map(int,input().split()))\nb=list(map(int,input().split()))\nneig=[0]*n\nfor i in range(n):\n    neig[i]=[0]\ninedges=[0]*n\nfor i in range(n):\n    if b[i]!=-1:\n        neig[i][0]+=1\n        neig[i].append(b[i]-1)\n        inedges[b[i]-1]+=1\nans=0\nbeg=[]\nen=[]\ntod=[]\nfor i in range(n):\n    if inedges[i]==0:\n        tod.append(i)\nwhile len(tod)>0:\n    x=tod.pop()\n    ans+=val[x]\n    if val[x]>0:\n        beg.append(x+1)\n    else:\n        en.append(x+1)\n    if neig[x][0]==1:\n        inedges[neig[x][1]]-=1\n        if inedges[neig[x][1]]==0:\n            tod.append(neig[x][1])\n        if val[x]>0:\n            val[neig[x][1]]+=val[x]\nprint(ans)\nprint(*beg,end=\" \")\nen.reverse()\nprint(*en)"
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
