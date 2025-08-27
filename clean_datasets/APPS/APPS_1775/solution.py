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
        _SRC = "n,m,k = map(int, input().split())\nmCnt = 0\nans = [0]*m\nstart = 0\nend = 0\nQ = [[] for i in range(m)]\n\nfor i in range(n):\n    A = list(map(int, input().split()))\n    z = 0\n    for j in range(m) :\n        while Q[j] and Q[j][-1][0] < A[j] :\n            Q[j].pop()\n        Q[j].append([A[j],i])\n        z += Q[j][0][0]\n    if z <= k :\n        end = i+1\n        if mCnt < end - start :\n            mCnt = end - start\n            for j in range(m) :\n                ans[j] = Q[j][0][0]\n    else :\n        while True :\n            z = 0\n            for j in range(m) :\n                if Q[j] and Q[j][0][1] == start :\n                    Q[j].pop(0)\n                if Q[j] : z += Q[j][0][0]\n            start += 1\n            if z<= k : break\n        end += 1\n            \nfor i in ans :\n    print(i, end = \" \")\n    \n\n\n\n\n\n\n\n\n\n\n\n\n\n    \n"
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
