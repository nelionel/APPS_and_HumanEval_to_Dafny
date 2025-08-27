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
        _SRC = "s1=input()\ns2=input()\nL={}\nL['h']=s1\nL['a']=s2\n\nn=int(input())\nD={}\nF={}\nfor i in range(n):\n    a=input().split()\n    m=int(a[0])\n    t=L[a[1]]\n    num=int(a[2])\n    c=a[3]\n    if((t,num) in D):\n        continue\n    if(c=='r' or (c=='y' and ((t,num) in F))):\n        D[(t,num)]=1\n        print(t,num,m)\n    else:\n        F[(t,num)]=1\n"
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
