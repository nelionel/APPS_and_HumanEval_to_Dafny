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
        _SRC = "import sys\nsys.setrecursionlimit(1000000000)\ninput = sys.stdin.readline\nn,w=map(int,input().split())\nknap=[[] for i in range(4)]\nw0,v=map(int,input().split())\nknap[0].append(v)\nfor i in range(n-1):\n    W,v=map(int,input().split())\n    knap[W-w0].append(v)\nfor i in range(4):\n    knap[i].sort(reverse=1)\n    knap[i]=[0]+knap[i]\nfor i in range(4):\n    for j in range(1,len(knap[i])):\n        knap[i][j]+=knap[i][j-1]\nans=0\nfor a in range(len(knap[0])):\n    for b in range(len(knap[1])):\n        for c in range(len(knap[2])):\n            for d in range(len(knap[3])):\n                if w0*a+(w0+1)*b+(w0+2)*c+(w0+3)*d<=w:\n                    ans=max(ans,knap[0][a]+knap[1][b]+knap[2][c]+knap[3][d])\nprint(ans)"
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
