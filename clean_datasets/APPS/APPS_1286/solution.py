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
        _SRC = "k = int(input())\nMOD = 10 ** 9 + 7\nantithree = pow(3, MOD - 2, MOD)\nantitwo = pow(2, MOD - 2, MOD)\npower = 1\nparity = False\nfor t in map(int, input().split()):\n    power *= t\n    power %= MOD - 1\n    if t % 2 == 0:\n        parity = True\nq = pow(2, power, MOD) * antitwo\nq %= MOD\nif parity:\n    p = (q + 1) * antithree\n    p %= MOD\nelse:\n    p = (q - 1) * antithree\n    p %= MOD    \nprint(p, q, sep = '/')"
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
