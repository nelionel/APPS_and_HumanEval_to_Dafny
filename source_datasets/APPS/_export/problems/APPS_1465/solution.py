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
        _SRC = "n,k=map(int,input().split())\na=list(input())\nans,cnt=list(list()),0\nwhile True :\n\tcur=list()\n\tfor i in range(n-1) :\n\t\tif a[i]=='R' and a[i+1]=='L' :\n\t\t\tcur.append(i)\n\t\t\tcnt+=1\n\tif len(cur)>0:\n\t\tans.append(cur.copy())\n\t\tfor i in cur :\n\t\t\ta[i],a[i+1]=a[i+1],a[i]\n\telse :\n\t\tbreak \nif len(ans)>k or cnt<k:\n\tprint(-1)\nelse :\n\tlst=list()\n\tdumb=k-len(ans)\n\tw,p=0,0\n\twhile dumb>0 :\n\t\tlst.append(\"1 \"+str(ans[w][p]+1)+\"\\n\")\n\t\tdumb-=1\n\t\tp+=1\n\t\tif p==len(ans[w]) :\n\t\t\tp=0\n\t\t\tw+=1\n\t\t\tdumb+=1\n\twhile w<len(ans) :\n\t\tlst.append(str(len(ans[w])-p)+\" \")\n\t\twhile p<len(ans[w]) :\n\t\t\tlst.append(str(ans[w][p]+1)+\" \")\n\t\t\tp+=1\n\t\tlst.append(\"\\n\")\n\t\tw+=1\n\t\tp=0\n\tprint(\"\".join(lst))"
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
