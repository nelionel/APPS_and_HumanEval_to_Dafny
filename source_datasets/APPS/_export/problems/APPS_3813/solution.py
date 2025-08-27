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
        _SRC = "N=int(input())\nP=[-1]+[int(i)-1 for i in input().split()]\nX=[int(i) for i in input().split()]\nQ=[[] for i in range(N)]\nfor i in range(1,N):\n    Q[P[i]].append(i)\ndp=[0 for i in range(N)]\nINF=10**9+7\ndef solve(i):\n    cur=[INF for j in range(X[i]+1)]\n    cur[0]=0\n    for j in Q[i]:\n        solve(j)\n        prv=[k for k in cur]\n        cur=[INF for k in range(X[i]+1)]\n        for acc in range(len(prv)):\n            if prv[acc]<INF:\n                if acc+X[j]<=X[i]:\n                    cur[acc+X[j]]=min(cur[acc+X[j]],prv[acc]+dp[j])\n                if acc+dp[j]<=X[i]:\n                    cur[acc+dp[j]]=min(cur[acc+dp[j]],prv[acc]+X[j])\n    dp[i]=min(cur)\nsolve(0)\nif dp[0]<INF:\n    print(\"POSSIBLE\")\nelse:\n    print(\"IMPOSSIBLE\")\n"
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
