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
        _SRC = "input()\na = list(map(int, input().split()))\nb = []\ni = j = 0\nwhile i < len(a):\n  while j < len(a) and a[j] == a[i]:\n    j += 1\n  if (j - i) % 2 == 1:\n    b += [a[i]]\n  i = j - (j - i) // 2\n  for k in range(i, j):\n    a[k] += 1\nprint(b[-1] - len(b) + 1)"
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
