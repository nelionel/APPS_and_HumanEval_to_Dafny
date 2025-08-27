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
        _SRC = "from sys import stdin\nc=int(stdin.readline().strip())\nfor cas in range(c):\n    n,m=list(map(int,stdin.readline().strip().split()))\n    s=list(map(int,stdin.readline().strip().split()))\n    sm=0\n    ans=[]\n    ind=-1\n    for i in range(n):\n        if m==1:\n            ind=i\n            break\n        sm+=s[i]\n        if sm%2!=0:\n            ans.append(i+1)\n            sm=0\n            m-=1\n    if ind==-1:\n        print(\"NO\")\n        continue\n    sm=sum(s[ind::])\n    if sm%2!=0:\n        ans.append(n)\n        print(\"YES\")\n        print(*ans)\n    else:\n        print(\"NO\")\n\n    \n\n"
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
