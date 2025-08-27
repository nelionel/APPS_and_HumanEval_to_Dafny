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
        _SRC = "n, m = list(map(int, input().split()))\nif n > m:\n  n, m = m, n\nif n == 1:\n  print(([0, 0, 0, 0, 1, 2][m % 6] + m // 6 * 3) * 2)\n  return\nif n == 2:\n  if m == 2:\n    print(0)\n  elif m == 3:\n    print(4)\n  elif m == 7:\n    print(12)\n  else:\n    print(n * m)\n  return\nprint((n * m) // 2 * 2)\n"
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
