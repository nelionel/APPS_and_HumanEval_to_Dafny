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
        _SRC = "def cin():\n    return list(map(int, input().split()))\n\ndef dfs(n):\n    if not C[n]:\n        C[n]=True\n        s[0]+=1\n    for i in B[n]:\n        if not C[i]:dfs(i)\n\nn,m,k=cin()\nA=cin()\nA=[i-1 for i in A]\nB=[list([]) for i in range(n)]\nC=[False for i in range(n)]\nans=mx=0\nfor i in range(m):\n    a,b=[i-1 for i in cin()]\n    B[a].append(b)\n    B[b].append(a)\n\nfor i in range(k):\n    s=[0]\n    dfs(A[i])\n    ans+=s[0]*(s[0]-1)//2\n    mx=max(mx,s[0])\n\nans-=mx*(mx-1)//2\nfor i in range(n):\n    if not C[i]:\n        s=[0]\n        dfs(i)\n        mx+=s[0]\n\nprint(ans-m+mx*(mx-1)//2)\n"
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
