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
        _SRC = "#!/usr/bin/env python3\n\ndef ri():\n    return list(map(int, input().split()))\n\nm = 10**9+7\ns = input()\nn = len(s)\no = [0 for i in range(len(s))]\nc = [0 for i in range(len(s))]\nfac = [0 for i in range(n)]\n\nfac[0] = 1\nfor i in range(1,n):\n    fac[i] = fac[i-1]*i%m\n\ninvfac = [pow(fac[i], m-2, m) for i in range(n)]\nif s[0] == '(':\n    o[0] = 1\nfor i in range(1,n):\n    if s[i] == '(':\n        o[i] = o[i-1] + 1\n    else:\n        o[i] = o[i-1]\n\nif s[n-1] == ')':\n    c[n-1] = 1\nfor i in range(n-2, -1, -1):\n    if s[i] == ')':\n        c[i] = c[i+1] + 1\n    else:\n        c[i] = c[i+1]\n\nans = 0\nfor i in range(n):\n    if s[i] == '(':\n        a = o[i]\n        b = c[i]\n        if a != 0 and b != 0:\n            ans += fac[a+b-1]*invfac[a]*invfac[b-1]\n            ans %= m\n\nprint(ans)\n\n"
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
