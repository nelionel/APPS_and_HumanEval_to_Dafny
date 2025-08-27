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
        _SRC = "t=int(input())\nfor i in ' '*t:\n    n,x=map(int,input().split())\n    s=input()\n    L=[0]\n    for i in s:\n        if i=='0':L.append(L[-1]+1)\n        else:L.append(L[-1]-1)\n    L.pop(0)\n    k=L[-1]\n    c=0\n    if x==0:c+=1\n    if k>0:\n        for i in L:\n            if i%k==x%k and i<=x:c+=1\n        print(c)\n    elif k<0:\n        for i in L:\n            if i%k==x%k and i>=x:c+=1\n        print(c)\n    else:\n        for i in L:\n            if i==x:c=-1\n        print(c)"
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
