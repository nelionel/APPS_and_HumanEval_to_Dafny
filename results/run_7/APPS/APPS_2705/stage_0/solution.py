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
        _SRC = "t=1\nfor _ in range(t):\n    n,m,k=(list(map(int,input().split())))\n    a=list(map(int,input().split()))\n    for i in range(n):\n        a[i]=a[i]%k\n    \n    s=1\n    for j in range(k):\n        ss=0\n        v=0\n        for i in range(n):\n            v+=min(abs(a[i]-j),k-abs(a[i]-j))\n            while ss<i and v>m:\n                v-=min(abs(a[ss]-j),k-abs(a[ss]-j))\n                ss+=1\n            s=max(s,i-ss+1)\n        \n    print(s)\n"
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
