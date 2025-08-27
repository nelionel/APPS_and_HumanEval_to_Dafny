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
        _SRC = "def ke(i):\n    return b[i]\nn,m=map(int,input().split())\na=[0]*m\nb=[0]*m\nc=[0]*m\ne=[]\nans=[0]*n\nfor i in range(m):\n    a[i],b[i],c[i]=map(int,input().split())\n    ans[b[i]-1]=m+1\n    e.append(i)\ne.sort(key=ke)\nfor i in range(m):\n    k=0\n    for j in range(a[e[i]]-1,b[e[i]]-1):\n        if ans[j]==0:\n            ans[j]=e[i]+1\n            k+=1\n        if k==c[e[i]]:\n            break\n    if k!=c[e[i]]:\n        print(-1)\n        return\nfor i in ans:\n    print(i,end=' ')"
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
