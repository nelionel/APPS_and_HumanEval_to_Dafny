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
        _SRC = "n = int(input())\np = [i for i in range(n + 1)]\n\nk = 1\nwhile(2 * k <= n):\n  k *= 2\nm = n + 1\nwhile m > 0:\n  while k >= m:\n    k //= 2\n  for i in range(m - k):\n    if k - i - 1 >= 0:\n      p[k + i], p[k - i - 1] = p[k - i - 1], p[k + i]\n  m = k - i - 1\n\nprint(n * (n + 1))\nprint(' '.join(map(str, p)))"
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
