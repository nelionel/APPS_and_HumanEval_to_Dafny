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
        _SRC = "n, m= list(map(int, input().split()))\ns=set()\nfor i in range(m):\n    x,y=list(map(int, input().split()))\n    s.add((x,y))\n\nif m*2 == n*(n-1)  or n<2 or n==2 and m==1:\n    print('NO')\n    return\n\nx, y = 0,0\nfor i in range(1,n+1):\n    for j in range(i+1,n+1):\n        if (i, j) not in s and (j, i) not in s:\n            x=i\n            y=j\n            break\nx-=1\ny-=1\nprint('YES')\nl = list(range(1,n+1))\nif x == 1:\n    y,x=x,y\nif y == 0:\n    x, y=y,x\nl[x], l[0] = 1, l[x]\nl[y], l[1] = 2, l[y]\nprint(*l)\nl[y]=1\nprint(*l)\n"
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
