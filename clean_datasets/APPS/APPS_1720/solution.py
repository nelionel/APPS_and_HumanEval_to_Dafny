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
        _SRC = "import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools\n\nsys.setrecursionlimit(10**7)\ninf = 10**20\neps = 1.0 / 10**15\nmod = 10**9+7\n\ndef LI(): return [int(x) for x in sys.stdin.readline().split()]\ndef LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]\ndef LF(): return [float(x) for x in sys.stdin.readline().split()]\ndef LS(): return sys.stdin.readline().split()\ndef I(): return int(sys.stdin.readline())\ndef F(): return float(sys.stdin.readline())\ndef S(): return input()\ndef pf(s): return print(s, flush=True)\n\n\ndef main():\n    n,m,k = LI()\n    a = [[-1] * (m+2)]\n    a += [[-1] + [inf if c=='.' else -1 for c in S()] + [-1] for _ in range(n)]\n    a += [[-1] * (m+2)]\n    x1,y1,x2,y2 = LI()\n    a[x1][y1] = 0\n    q = [(x1,y1)]\n    qi = 0\n    dy = [-1,1,0,0]\n    dx = [0,0,-1,1]\n    while qi < len(q):\n        x,y = q[qi]\n        qi += 1\n        nd = a[x][y] + 1\n        for di in range(4):\n            for j in range(1,k+1):\n                ny = y + dy[di] * j\n                nx = x + dx[di] * j\n                if a[nx][ny] > nd:\n                    if ny == y2 and nx == x2:\n                        return nd\n                    a[nx][ny] = nd\n                    q.append((nx,ny))\n                elif a[nx][ny] < nd:\n                    break\n\n    if a[x2][y2] < inf:\n        return a[x2][y2]\n    return -1\n\n\nprint(main())\n\n\n"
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
