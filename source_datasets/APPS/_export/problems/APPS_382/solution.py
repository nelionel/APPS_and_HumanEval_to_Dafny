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
        _SRC = "n,m,q = list(map(int,input().split()))\ns = input()\nt = input()\nl = []\nr = []\nfor i in range(n-m+1):\n    if s[i:i+m] == t:\n        l.append(i)\n        r.append(i+m-1)\nfor i in range(q):\n    x,y = list(map(int,input().split()))\n    x-=1\n    y-=1\n    ans = 0\n    for j in range(len(l)):\n        if x <= l[j] and y >= r[j]:\n            ans+=1\n    print(ans)\n"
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
