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
        _SRC = "a,b,w,x,c=list(map(int,input().split()))\nans=0\nbb=b\nbenefit=0\nVisited=[False]*1003\nCycleCost=-1\nwhile(1):\n    if(c<=a):\n        break\n    if(Visited[b]!=False):\n        CycleCost=ans-Visited[b][1]\n        CycleBenefit=benefit-Visited[b][0]\n        CycleBegining=b\n        break\n    Visited[b]=(benefit,ans)\n    if(b<x):\n        b=w-(x-b)\n        ans+=1\n    elif(b>=x):\n        b-=x\n        ans+=1\n        benefit+=1\n    if(benefit==c-a):\n        break\n\nif(CycleCost==-1):\n    print(ans)\nelse:\n    c-=benefit\n    diff=c-a\n    xx=diff//CycleBenefit\n    if(xx!=0):\n        xx-=1\n        ans+=xx*CycleCost\n        diff-=xx*CycleBenefit\n    b=CycleBegining\n    while(diff>0):\n        if(b<x):\n            b=w-(x-b)\n            ans+=1\n        else:\n            b-=x\n            ans+=1\n            diff-=1\n    print(ans)\n        \n"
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
