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
        _SRC = "import sys\ndef solve():\n    readline = sys.stdin.readline\n    write = sys.stdout.write\n    MOD = 998244353\n\n    N = int(readline())\n    P = [list(map(int, readline().split())) for i in range(N)]\n\n    P.sort()\n\n    Y = [y for x, y in P]\n\n    def compress(X):\n        *XS, = set(X)\n        XS.sort()\n        return list(map({e: i for i, e in enumerate(XS)}.__getitem__, X))\n    Y = compress(Y)\n\n    data = [0]*(N+1)\n    def add(k, x):\n        while k <= N:\n            data[k] += x\n            k += k & -k\n    def get(k):\n        s = 0\n        while k:\n            s += data[k]\n            k -= k & -k\n        return s\n\n    pow2 = [1]*(N+1)\n    r = 1\n    for i in range(1, N+1):\n        pow2[i] = r = r * 2 % MOD\n\n    def gen(add, get, pow2):\n        for i, y in enumerate(Y):\n            v = get(y+1); add(y+1, 1)\n            p1 = pow2[v]; p0 = pow2[y - v]\n            q1 = pow2[i - v]; q0 = pow2[(N - y - 1) - (i - v)]\n            yield (p0 + p1 + q0 + q1 - (p0 + q1) * (p1 + q0)) % MOD\n    write(\"%d\\n\" % ((sum(gen(add, get, pow2)) + N*pow2[N] - N) % MOD))\nsolve()"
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
