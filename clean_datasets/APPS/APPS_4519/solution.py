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
        _SRC = "q=int(input())\nfor t in range(q):\n    n,k=map(int,input().split())\n    a=input()\n    ko=0\n    used=[0]*n\n    ans=''\n    g=True\n    for i in range(n):\n        if a[i]=='1':\n            ko+=1\n        else:\n            if ko<=k:\n                k-=ko\n                ans=ans+'0'\n            else:\n                for j in range(ko-k):\n                    ans=ans+'1'\n                ans=ans+'0'\n                for j in range(k):\n                    ans=ans+'1'\n                for j in range(i+1,n):\n                    ans=ans+a[j]\n                print(ans)\n                g=False\n                break\n    if g==True:\n        for j in range(ko):\n            ans=ans+'1'\n        print(ans)"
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
