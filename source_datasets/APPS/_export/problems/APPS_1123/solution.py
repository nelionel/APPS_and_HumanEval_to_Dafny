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
        _SRC = "#!/usr/bin/env python\nn, k = list(map(int, input().split()))\nmod = 10**9+7\n\nd = [-1 for _ in range(k+1)]\nd[k] = 1 \n\nfor i in range(k-1, 0, -1):\n    d[i] = pow(k//i, n, mod)\n    j = 2*i \n    while j <= k:\n        d[i] -= d[j]\n        j += i\n\n#print('d =', d)\nans = 0 \nfor i in range(1, k+1):\n    ans += (i*d[i])%mod\nprint((ans%mod))\n"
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
