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
        _SRC = "n,m=list(map(int,input().split()))\na=[]\n\ntot=0\n\nrow=[]\ncol=[]\nn1='row'\nn2='col'\nfor _ in range(n):\n    a+=[[int(f)for f in input().split()]]\nif n>m:\n    a=list(map(list,list(zip(*a))))\n    n,m=m,n\n    n1,n2=n2,n1\nfor x in range(n):\n    for y in range(min(a[x])):\n        row+=[x+1]\n    tot+=sum(a[x])\nfor x in range(m):\n    t=a[0][x]-min(a[0])\n    if t<=0:t=0\n    for y in range(t):\n        col+=[x+1]\nt=len(row)+len(col)\nif tot-m*len(row)-n*len(col)==0:\n    print(t)\n    for x in row:\n        print(n1,x)\n    for x in col:\n        print(n2,x)\nelse:print(-1)\n"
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
