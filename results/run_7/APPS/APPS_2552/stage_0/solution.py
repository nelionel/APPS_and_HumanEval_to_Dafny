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
        _SRC = "import sys\ninput = sys.stdin.readline\nT = int(input())\n\n\n\nfor testcase in range(1,T+1):\n    n,m = map(int,input().split())\n    p = tuple(map(int,input().split()))\n    h = tuple(map(int,input().split()))\n\n    a = [0]*n\n    b = [0]*n\n\n    edge = [[] for i in range(n)]\n    for _ in range(n-1):\n        x,y = map(int,input().split())\n        edge[x-1].append(y-1)\n        edge[y-1].append(x-1)\n    \n    par = [-1]*n\n    tank = [0]\n    order = []\n    while tank:\n        now = tank.pop()\n        order.append(now)\n        for e in edge[now]:\n            if par[now] != e:\n                par[e] = now\n                tank.append(e)\n    flag = True\n    for e in order[::-1]:\n        if (a[e]-b[e]-p[e] <= h[e] <= a[e]+b[e]+p[e]) and (h[e]+a[e]+b[e]+p[e])%2 == 0:\n            if e != 0:\n                a[par[e]] += (h[e]+a[e]+b[e]+p[e])//2\n                b[par[e]] += (h[e]+a[e]+b[e]+p[e])//2 - h[e]\n        else:\n            flag = False\n            break\n    if flag:\n        print(\"YES\")\n    else:\n        print(\"NO\")"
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
