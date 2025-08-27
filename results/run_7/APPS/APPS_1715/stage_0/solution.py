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
        _SRC = "from bisect import bisect_left\n\nA, B, Q = map(int, input().split())\nS = [int(input()) for _ in range(A)]\nT = [int(input()) for _ in range(B)]\n\nx = []\nfor s in S:\n    idx = bisect_left(T, s)\n    if idx == 0:\n        x.append(abs(s-T[0]))\n    elif idx == B:\n        x.append(abs(s-T[-1]))\n    else:\n        x.append(min(abs(s-T[idx]), abs(s-T[idx-1])))\n\ny = []\nfor t in T:\n    idx = bisect_left(S, t)\n    if idx == 0:\n        y.append(abs(t-S[0]))\n    elif idx == A:\n        y.append(abs(t-S[-1]))\n    else:\n        y.append(min(abs(t-S[idx]), abs(t-S[idx-1])))\n\nfor _ in range(Q):\n    X = int(input())\n\n    sa = 0\n    si = bisect_left(S, X)\n\n    if si == 0:\n        sa = x[0]+abs(S[0]-X)\n    elif si == A:\n        sa = x[-1]+abs(S[-1]-X)\n    else:\n        sa = min(x[si]+abs(S[si]-X), x[si-1]+abs(S[si-1]-X))\n\n    ti = bisect_left(T, X)\n\n    if ti == 0:\n        ta = y[0]+abs(T[0]-X)\n    elif ti == B:\n        ta = y[-1]+abs(T[-1]-X)\n    else:\n        ta = min(y[ti]+abs(T[ti]-X), y[ti-1]+abs(T[ti-1]-X))\n    \n    print(min(sa, ta))"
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
