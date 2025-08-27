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
        _SRC = "from collections import deque\nfrom copy import deepcopy\n\nh,w = map(int,input().split())\ns = [list(input()) for i in range(h)]\nt = ((0,1),(1,0),(-1,0),(0,-1))\nm = 0\nfor sy in range(h):\n    for sx in range(w):\n        if s[sy][sx] == \"#\":\n            continue\n        ss = deepcopy(s)\n        ss[sy][sx] = \"#\"\n        q = deque([(0,sy,sx)])\n        max_cost = 0\n        my,mx = 0,0\n        while(q):\n            cost,y,x = q.popleft()\n            max_cost = max(max_cost,cost)\n            cost += 1\n            for i,j in t:\n                ny = y+i\n                nx = x+j\n                if 0 <= ny < h and 0 <= nx < w:\n                    if ss[ny][nx] == \".\":\n                        q.append((cost,ny,nx))\n                        ss[ny][nx] = \"#\"\n        m = max(m,max_cost)\nprint(m)"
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
