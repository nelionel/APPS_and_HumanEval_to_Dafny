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
        _SRC = "n, m, x, y, z, p = list(map(int, input().split()))\nn, m, x, y, z = n + 1, m + 1, x % 4, y % 2, (4 - z) % 4\n\ndef a(i, j, n, m, k):\n    if k == 0: return i, j, n, m\n    if k == 1: return j, n - i, m, n\n    if k == 2: return n - i, m - j, n, m\n    return m - j, i, m, n\n\ndef b(i, j, m, k):\n    if k == 0: return i, j\n    if k == 1: return i, m - j\n\nfor i in range(p):\n    u, v = list(map(int, input().split()))\n    u, v, q, p = a(u, v, n, m, x)\n    u, v = b(u, v, p, y)\n    u, v, q, p = a(u, v, q, p, z)\n    print(u, v)\n\n"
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
