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
        _SRC = "n=int(input())\na=list(map(int,input().split()))\nr=[0]*(n+1)\nfor i in range(n):\n    d={}\n    v=-1\n    for j in range(i,n):\n        t=d.get(a[j],0)+1\n        d[a[j]]=t\n        if t>v or t==v and a[j]<m:\n            v=t\n            m=a[j]\n        r[m]+=1\nprint(' '.join(map(str,r[1:])))"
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
