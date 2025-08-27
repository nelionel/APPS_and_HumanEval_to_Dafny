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
        _SRC = "m = 998244353\nn = 5050\nmi = [1] * n\nfor i in range(2, n):\n\tmi[i] = (-(m//i) * mi[m%i]) % m;\nf = [1] * n\ng = [1] * n\nfor i in range(2, n):\n\tf[i] = (f[i-1] * i) % m\n\tg[i] = (g[i-1] * mi[i]) % m\n\t\ndef calc(x, y):\n\ts = 1\n\tp = f[x] * f[y]\n\tfor i in range(1, min(x, y)+1):\n\t\tden = g[i] * g[x-i] * g[y-i]\n\t\ts += p * den % m\n\treturn s\n\na, b, c = map(int, input().split())\nans = calc(a, b) * calc(b, c) * calc(c, a) % m\nprint(ans)"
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
