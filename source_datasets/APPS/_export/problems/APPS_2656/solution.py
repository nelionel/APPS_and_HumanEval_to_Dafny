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
        _SRC = "from functools import reduce\ndef comb(n, max_k, mod):\n    \"\"\"\n    (n,k) := n\u500b\u304b\u3089k\u500b\u9078\u3076\u7d44\u307f\u5408\u308f\u305b\n    k = 0~max_K\u307e\u3067\u3092\u8a08\u7b97\u3057\u3066\u8fd4\u3059\n    \"\"\"\n    res = [1]*(max_k+1)\n    t = 1\n    for i in range(max_k+1):\n        res[i] *= t\n        t *= n-i\n        t %= mod\n\n    n = reduce(lambda x,y: (x*y)%mod, range(1,max_k+1), 1)\n    n = pow(n,-1, mod)\n\n    for i in reversed(range(max_k+1)):\n        res[i] *= n\n        res[i] %= mod\n        n *= i\n        n %= mod\n    return res\n\nMOD = 10**9+7\n\nK = int(input())\nN = len(input())\n\nres = 0\nx = 1\n\ncom = comb(N+K, K, MOD)\n\nfor c in com:\n    res += x*c\n    res %= MOD\n    x *= 25\n    x %= MOD\n\nprint(res)"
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
