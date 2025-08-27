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
        _SRC = "n, x = map(int, input().split())\nt = list(map(int, input().split()))\nm = min(t[: x])\nif m == 0:\n    i = x - 1\n    while t[i]: i -= 1\n    t[i + 1: x] = [j - 1 for j in t[i + 1: x]]\n    t[i] = x - i - 1\nelse:\n    t[: x] = [i - 1 for i in t[: x]]\n    m = min(t)\n    if m: t = [i - m for i in t]\n    i = n - 1    \n    while t[i]: i -= 1\n    t[i + 1: ] = [j - 1 for j in t[i + 1: ]]\n    t[i] = x + m * n + n - i - 1\nprint(' '.join(map(str, t)))"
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
