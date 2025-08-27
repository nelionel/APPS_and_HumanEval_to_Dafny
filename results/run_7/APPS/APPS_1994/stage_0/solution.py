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
        _SRC = "s = input()\nn = len(s)\np = [0] * n\nk = 0\nfor i in range(1, n):\n  while k != 0 and s[k] != s[i]:\n    k = p[k - 1]\n  if s[k] == s[i]:\n    k += 1\n  p[i] = k\na = []\nk = n\nwhile k != 0:\n  a += [k]\n  k = p[k - 1]\nc = [0] * (n + 1)\nfor i in range(n):\n  c[p[i]] += 1\nfor i in range(n - 1, 1, -1):\n  c[p[i - 1]] += c[i]\nprint(len(a))\nfor t in reversed(a):\n  print(t, c[t] + 1)"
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
