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
        _SRC = "from functools import lru_cache\nN, K = list(map(int, input().split()))\nP = 998244353\nA = [K+100] + [int(a) for a in input().split()] + [K+j for j in range(1, 10)]\n# A = [K+100] + [1, 2] + [-1 for a in range(N-4)] + [3,4]+ [K+j for j in range(1, 10)]\n\nX = [[0,0] for _ in range(N//2+5)]\nX[0][0] = 1\nfor i in range(1, N//2+2):\n    X[i][0] = X[i-1][1]\n    X[i][1] = (X[i-1][0] * (K-1) + X[i-1][1] * (K-2)) % P\n    \nY = [[0,0] for _ in range(N//2+5)]\nY[0][1] = 1\nfor i in range(1, N//2+2):\n    Y[i][0] = Y[i-1][1]\n    Y[i][1] = (Y[i-1][0] * (K-1) + Y[i-1][1] * (K-2)) % P\n    \ndef calc(l, a, b):\n    if a > K and b > K:\n        return (K * pow(K-1, l-1, P)) % P\n    if a > K or b > K:\n        return pow(K-1, l, P)\n    if a == b:\n        return X[l+1][0]\n    else:\n        return Y[l+1][0]\n\n\n\nl = 0\nans = 1\nfor j in range(2):\n    pre = K + 50 + j\n    for i in range(j, N+5, 2):\n        if A[i] == -1:\n            l += 1\n        elif l > 0:\n            ans *= calc(l, pre, A[i])\n            ans %= P\n            pre = A[i]\n            l = 0\n        elif pre == A[i]:\n            # print(A)\n            ans = 0\n            break\n        else:\n            pre = A[i]\n\nprint(ans%P)\n"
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
