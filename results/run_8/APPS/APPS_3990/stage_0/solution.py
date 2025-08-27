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
        _SRC = "from collections import deque\nn,m=map(int,input().split())\na=[set() for i in range(n+1)]\nfor i in range(m):\n    x,y=map(int,input().split())  \n    a[x].add(y)\n    a[y].add(x)\nif n not in a[1]:\n    t=True\nelse:\n    t=False\nq=deque()\nq.append(1)\nz = [-1 for i in range(n+1)]\nz[1] = 0\nwhile len(q) > 0:\n    v = q.popleft()\n    for i in range(1, n+1):\n        if t ^ (i in a[v]):\n            continue\n        if z[i]==-1:\n            z[i]=z[v]+1\n            q.append(i)\n            if i == n:\n                print(z[i])\n                return\nprint(-1) "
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
