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
        _SRC = "n,k=map(int,input().split())\na=list(map(int,input().split()))\np=1000\nfirst=1\nfor i in range(n):\n    if a[i]>k*i:\n        now=0\n        f=a[i]-k*i\n        for j in range(i):\n            if a[j]!=f+k*j:\n                now+=1\n        for j in range(i+1,n):\n            if a[j]!=f+j*k:\n                now+=1\n        if now<p:\n            p=now\n            first=f\nprint(p)\nfor i in range(n):\n    if a[i]!=first+k*i:\n        print('+' if a[i]<first+k*i else '-',i+1,abs(a[i]-first-k*i))"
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
