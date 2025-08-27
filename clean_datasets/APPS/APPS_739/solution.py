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
        _SRC = "import copy\nimport sys\n\nstdin = sys.stdin\n\nni = lambda: int(ns())\nna = lambda: list(map(int, stdin.readline().split()))\nns = lambda: stdin.readline().rstrip()  # ignore trailing spaces\n\nL,A,B,mod = na()\n\nlow = 1\nhigh = 10\n\n\ndef matpow(M, v, e, mod):\n    A = copy.deepcopy(M)\n    w = copy.deepcopy(v)\n    while e > 0:\n        if e&1:\n            w = mulv(A, w, mod)\n        A = mul(A, A, mod)\n        e >>= 1\n    return w\n\n\ndef mulv(M, v, mod):\n    n = len(M)\n    m = len(v)\n    ret = [0] * n\n    for i in range(n):\n        s = 0\n        for j in range(m):\n            s += M[i][j] * v[j]\n        ret[i] = s % mod\n    return ret\n\n\ndef mul(A, B, mod):\n    n = len(A)\n    m = len(B)\n    o = len(B[0])\n    ret = [[0] * o for _ in range(n)]\n    for i in range(n):\n        for j in range(o):\n            s = 0\n            for k in range(m):\n                s += A[i][k] * B[k][j]\n            ret[i][j] = s % mod\n    return ret\n\n\n# x = x * high + val\n# val += B\n# (high 1 0)\n# (0 1 1)\n# (0 0 1)\n\nv = [0, A, B]\nra = A\n\nwhile low < 1e18:\n    mat = [[high%mod, 1, 0], [0, 1, 1], [0, 0, 1]]\n    step = max(0, min(L, (high-ra+B-1)//B))\n    v = matpow(mat, v, step, mod)\n    # print(low, high, step, ra + B*step, v)\n    ra = ra + B * step\n    L -= step\n\n    low *= 10\n    high *= 10\n\nprint((v[0]))\n"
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
