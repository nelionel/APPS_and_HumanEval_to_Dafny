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
        _SRC = "N, K = map(int, input().split())\nS = []; T = []\nfor x in range(1, int(N**.5)+1):\n    if N % x == 0:\n        S.append(x)\n        if x*x < N:\n            T.append(N//x)\nT.reverse()\nS += T\nM = len(S)\nU = []\n\nMOD = 10**9 + 7\nans = 0\nv = 0\nfor i in range(M):\n    x = S[i]\n    v = pow(K, (x+1)//2, MOD)\n    for j in range(i):\n        y = S[j]\n        if x % y == 0:\n            v -= U[j]\n    U.append(v % MOD)\n    ans = (ans + (v * x if x & 1 else v * (x//2))) % MOD\nprint(ans)"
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
