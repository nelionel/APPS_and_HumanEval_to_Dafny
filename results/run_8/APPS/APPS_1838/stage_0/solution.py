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
        _SRC = "n,m,q=list(map(int,input().split()))\na=input().split()\nc={x:([x],[]) for x in a}\nfor i in range(m):\n    t,x,y=input().split()\n    if t=='2':\n        sign=1\n    else: sign=0\n    if c[x][0] is c[y][1-sign]:\n        print(\"NO\")\n        continue\n    print(\"YES\")\n    if c[x][0] is c[y][sign]:\n        continue\n    c1,c2=c[x],c[y]\n    if len(c1[0])+len(c1[1])<len(c2[0])+len(c2[1]):\n        c1,c2=c2,c1\n    s1,a1=c1\n    if sign==0:\n        s2,a2=c2\n    else:\n        a2,s2=c2\n    s1+=s2\n    a1+=a2\n    cs=s1,a1\n    for x in s2:\n        c[x]=cs\n    ca=a1,s1\n    for x in a2:\n        c[x]=ca\nfor i in range(q):\n    x,y=input().split()\n    if c[x][0] is c[y][0]:\n        print(1)\n    elif c[x][0] is c[y][1]:\n        print(2)\n    else:\n        print(3)\n"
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
