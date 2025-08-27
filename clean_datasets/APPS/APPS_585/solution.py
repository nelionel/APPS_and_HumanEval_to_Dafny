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
        _SRC = "import sys\ninput = sys.stdin.readline\nn,m=map(int,input().split())\na=list(map(int,input().split()))\nb=list(map(int,input().split()))\nmod=998244353\nsol=1\ni=n-1\nj=m-1\nwhile sol>0 and j>=0:\n    goal=b[j]\n    s=0\n    r=False\n    while i>=0 and a[i]>=goal:\n        if r:\n            s+=1\n        else:\n            if a[i]==goal:\n                r=True\n                s=1\n        i-=1\n    if j==0:\n        s=min(s,1)\n        if i>=0:\n            s=0\n    sol*=s\n    sol%=mod\n    j-=1\nprint(sol)"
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
