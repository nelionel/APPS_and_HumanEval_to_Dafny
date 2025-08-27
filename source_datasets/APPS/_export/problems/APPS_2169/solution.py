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
        _SRC = "h,w,d = map(int,input().split())\na = [0]*h\nfor i in range(h):\n    a[i] = list(map(int,input().split()))\nnum = [[] for i in range(w*h+1)]\nfor i in range(h):\n    for j in range(w):\n        num[a[i][j]].append([i,j])\ns = [0]*(h*w+1)\nfor i in range(1,h*w-d+1):\n    s[d+i] = s[i] + abs(num[d+i][0][0]-num[i][0][0]) + abs(num[d+i][0][1]-num[i][0][1])\nq = int(input())\nfor i in range(q):\n    L,R = map(int,input().split())\n    print(s[R]-s[L])"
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
