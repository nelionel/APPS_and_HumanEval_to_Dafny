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
        _SRC = "from sys import stdin\nn,m=list(map(int,stdin.readline().strip().split()))\ns=list(map(int,stdin.readline().strip().split()))\nans=[0 for i in range(n)]\nsm=[0 for i in range(n)]\nsm1=[0 for i in range(n)]\nfor i in range(n):\n    if i==0:\n        sm[i]=s[i]\n    else:\n        sm[i]=sm[i-1]+s[i]\nfor i in range(n-1,-1,-1):\n    if i==n-1:\n        sm1[i]=s[i]\n    else:\n        sm1[i]=sm1[i+1]+s[i]\nfor i in range(n):\n    if sm[i]<=m:\n        continue\n    x=sm[i]\n    s2=s[0:i]\n    s2.sort()\n    r=0\n    while x>m:\n        x-=s2[-1]\n        s2.pop()\n        r+=1\n    ans[i]=r\nprint(*ans)\n        \n"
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
