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
        _SRC = "u = v = 0\na, b = input(), input()\nn, m = len(a), len(b)\nif n > m: b = '0' * (n - m) + b\nelse: a = '0' * (m - n) + a\nfor i in range(max(n, m)):\n    u, v = v + u, u + int(a[i]) - int(b[i])\n    if u > 1:\n        print('>')\n        return\n    elif u < -1:\n        print('<')\n        return\nd = 2 * v + u\nif u == v == 0: print('=')\nelif u >= 0 and d >= 0: print('>')\nelif u <= 0 and d <= 0: print('<')\nelse: print('>' if (u * u > v * (v + u)) ^ (u < 0) else '<')"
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
