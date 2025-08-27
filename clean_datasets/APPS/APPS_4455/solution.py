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
        _SRC = "def ke(i):\n    return a[i]\nn,m=map(int,input().split())\na=list(map(int,input().split()))\nb=[]\nfor i in range(n):\n    b.append(i)\nb.sort(key=ke)\nans=[0]*n\nk=0\nfor i in range(1,n):\n    if a[b[i]]==a[b[i-1]]:\n        k+=1\n        ans[b[i]]=i-k\n    else:\n        k=0\n        ans[b[i]]=i\nfor i in range(m):\n    r1,r2=map(int,input().split())\n    if (a[r1-1]>a[r2-1]):\n        ans[r1-1]-=1\n    elif a[r1-1]<a[r2-1]:\n        ans[r2-1]-=1\nfor i in ans:\n    print(i, end=' ')"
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
