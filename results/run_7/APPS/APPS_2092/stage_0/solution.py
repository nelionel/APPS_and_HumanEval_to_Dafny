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
        _SRC = "\nfrom collections import defaultdict,deque\nimport sys,heapq,bisect,math,itertools,string,queue,copy,time\nsys.setrecursionlimit(10**8)\nINF = float('inf')\nmod = 10**9+7\neps = 10**-7\ndef inp(): return int(sys.stdin.readline())\ndef inpl(): return list(map(int, sys.stdin.readline().split()))\ndef inpl_str(): return list(sys.stdin.readline().split())\n\nM,N,K,T = inpl()\nAA = inpl()\n\nDD_di = []\nLR = []\nfor i in range(K):\n    L,R,D = inpl()\n    LR.append((L,R))\n    DD_di.append((D,i))\n\nDD_di.sort()\nDD_d = [D for D,i in DD_di]\n\ndef solve(x):\n    idx = bisect.bisect_right(DD_d, x)\n    path = [0]*(N+2)\n    for D,i in DD_di[idx:]:\n        L,R = LR[i]\n        path[L] += 1\n        path[R+1] -= 1\n\n    t = N+1\n    bp = path[0]\n    for i in range(1,N+2):\n        p = bp + path[i]\n        if p > 0:\n            t += 2\n        bp = p\n\n    return t <= T\n\n\nOK = (10**5) * 2 + 10\nNG = -1\n\nwhile OK-NG > 1:\n    mid = (OK+NG)//2\n    if solve(mid):\n        OK = mid\n    else:\n        NG = mid\n\nans = 0\nfor A in AA:\n    if A >= OK:\n        ans += 1\n\nprint(ans)\n"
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
