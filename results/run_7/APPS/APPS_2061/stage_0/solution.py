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
        _SRC = "import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time\n\nsys.setrecursionlimit(10**7)\ninf = 10**10\nmod = 10**9 + 7\n\ndef f():\n    n,m,k = list(map(int, input().split()))\n    a = [[inf]*(m+2)]\n    g = []\n    for _ in range(n):\n        a.append([inf] + [_ for _ in input()] + [inf])\n        g.append([False]*m)\n    a.append([[inf]*(m+2)])\n\n    c = 0\n    for i in range(1,n+1):\n        if a[i][1] == '.':\n            a[i][1] = -1\n        if a[i][-2] == '.':\n            a[i][-2] = -1\n    for j in range(1,m+1):\n        if a[1][j] == '.':\n            a[1][j] = -1\n        if a[-2][j] == '.':\n            a[-2][j] = -1\n\n    def ff(n1,n2):\n        for i in range(1,n+1):\n            for j in range(1,m+1):\n                if a[i][j] == n1:\n                    a[i][j] = n2\n    ff('*', inf)\n\n    for i in range(1,n+1):\n        for j in range(1,m+1):\n            if a[i][j] == '.':\n                mc = [inf]\n                if a[i-1][j] != '.': mc.append(a[i-1][j])\n                if a[i+1][j] != '.': mc.append(a[i+1][j])\n                if a[i][j+1] != '.': mc.append(a[i][j+1])\n                if a[i][j-1] != '.': mc.append(a[i][j-1])\n                mm = min(mc)\n                if mm < inf:\n                    a[i][j] = mm\n                    for t in [_ for _ in mc if _ < inf and _ != mm]:\n                        ff(t,mm)\n                else:\n                    a[i][j] = c\n                    c += 1\n    cnt = [0] * c\n    for i in range(1,n+1):\n        for j in range(1,m+1):\n            if -1 < a[i][j] < c:\n                cnt[a[i][j]] += 1\n    cnt2 = [_ for _ in cnt if _ > 0]\n    r = 0\n    for _i in range(len(cnt2) - k):\n        cnt2 = [_ for _ in cnt if _ > 0]\n        mm = min(cnt2)\n        ind = cnt.index(mm)\n        cnt[ind] = 0\n        r += mm\n        for i in range(1,n+1):\n            for j in range(1,m+1):\n                if a[i][j] == ind:\n                    a[i][j] = '*'\n\n    print(r)\n\n    for i in range(1,n+1):\n        s = ''\n        for j in range(1,m+1):\n            c = a[i][j]\n            if c == '*':\n                s += c\n            elif c == inf:\n                s += '*'\n            else:\n                s += '.'\n        print(s)\n\nf()\n"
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
