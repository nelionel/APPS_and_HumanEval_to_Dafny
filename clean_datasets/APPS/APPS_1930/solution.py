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
        _SRC = "MOD = 998244353\ndef power(x, n) :\n    ans = 1\n    while (n) :\n        if ((n & 1) == 1) :\n            ans = ans * x % MOD\n        x = x * x % MOD\n        n = n // 2\n    return ans\n\nn = int(input())\na = list(map(int, input().split()))\nb = [0 for i in range(n + 1)]\n\ndef add(x, v) :\n    while (x <= n) : \n        b[x] = b[x] + v\n        x = x + (x & -x)\ndef get(x) :\n    ans = 0\n    while (x) :\n        ans = ans + b[x]\n        x = x - (x & -x)\n    return ans\n\nanss = 0\nfor i in range(n) :\n    if (a[i] != -1) :\n        add(a[i], 1)\n        anss = anss + get(n) - get(a[i])\n\nanss = anss % MOD\ntotal = 0\n\nsur = [0] + [1 for i in range(n)]\nfor i in range(n) :\n    if (a[i] == -1) :\n        total = total + 1\n    else :\n        sur[a[i]] = 0\n\nif (total == 0) : \n    print(anss) \n    return\nfor i in range(1, n + 1) : \n    sur[i] = sur[i] + sur[i - 1]\n\ndead = 0\n\nansa = 0\nfor i in range(n) :\n    if (a[i] != -1) :\n        ansa = ansa + sur[a[i]] * (total - dead) + (sur[n] - sur[a[i]]) * dead\n    else : \n        dead = dead + 1\n\nans = (ansa * 4 + anss * 4 * total + total * total * (total - 1)) % MOD\nans = (ans * power(4 * total, MOD - 2)) % MOD\nprint(ans) \n\n"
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
