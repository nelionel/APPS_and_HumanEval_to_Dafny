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
        _SRC = "MOD = 10**9 + 7\nm, N = list(map(int, input().split()))\n\nbinom = [[1] + [0 for i in range(m)] for j in range(m + 1)]\nfor n in range(1, m + 1):\n    for k in range(1, n + 1):\n        binom[n][k] = (binom[n - 1][k] + binom[n - 1][k - 1]) % MOD\n\nbell = [0 for n in range(m + 1)]\nbell[0] = bell[1] = 1\nfor n in range(1, m):\n    for k in range(n + 1):\n        bell[n + 1] += bell[k] * binom[n][k]\n        bell[n + 1] %= MOD\n#print(bell)\n\nbags = [0 for i in range(m)]\nfor it in range(N):\n    for i, z in enumerate(input()):\n        if z == '1':\n            bags[i] |= (1 << it)\ndifs = set(bags)\nsol = 1\nfor mask in difs:\n    sol = sol * bell[bags.count(mask)] % MOD\nprint(sol)\n"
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
