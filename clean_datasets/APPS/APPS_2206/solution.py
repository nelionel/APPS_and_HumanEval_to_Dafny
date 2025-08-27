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
        _SRC = "import sys\nfrom array import array\n\nn = int(input())\nedge = [list(map(int, input().split())) for _ in range(n)]\nmod = 10**9 + 7\n\ndp_f = [array('i', [-1])*n for _ in range(n)]\ndp_g = [array('i', [-1])*n for _ in range(n)]\n\n\nfor i in range(n):\n    dp_f[i][i] = dp_g[i][i] = 1\nfor i in range(n-1):\n    dp_f[i][i+1] = dp_g[i][i+1] = 1 if edge[i][i+1] else 0\n\n\ndef f(l, r):\n    if dp_f[l][r] != -1:\n        return dp_f[l][r]\n\n    dp_f[l][r] = g(l, r) if edge[l][r] else 0\n    for m in range(l+1, r):\n        if edge[l][m]:\n            dp_f[l][r] = (dp_f[l][r] + g(l, m) * f(m, r)) % mod\n\n    return dp_f[l][r]\n\n\ndef g(l, r):\n    if dp_g[l][r] != -1:\n        return dp_g[l][r]\n\n    dp_g[l][r] = f(l+1, r)\n    for m in range(l+1, r):\n        dp_g[l][r] = (dp_g[l][r] + f(l, m) * f(m+1, r)) % mod\n\n    return dp_g[l][r]\n\n\nprint(f(0, n-1))"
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
