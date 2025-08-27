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
        _SRC = "p, k = map(int, input().split())\nu = 10 * k - 1\nv = pow(10, p - 1, u) - k\nfor y in range(k, 10):\n    if (y * v) % u == 0:\n        q = d = 9 * y\n        while q % u: q = 10 * q + d\n        q = str(q // u)\n        print(q * (p // len(q)))\n        break\nelse: print('Impossible')"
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
