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
        _SRC = "a = input()\nk = int(input())\nn = len(a)\nans = 0\nMOD = 10 ** 9 + 7\nm = 1 - pow(2, n * k, MOD)\nm *= pow(1 - pow(2, n, MOD), MOD - 2, MOD)\nm %= MOD\nfor i in range(n - 1, -1, -1):\n    if a[i] == '0' or a[i] == '5':  \n        ans += (m * pow(2, i, MOD)) % MOD\nans = ans % MOD\nif ans < 0:\n    ans += MOD\nprint(ans)\n    \n"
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
