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
        _SRC = "import sys\n\ndef solve():\n      input = sys.stdin.readline\n      N, Q = map(int, input().split())\n      total = (N - 2) ** 2\n      rb = N\n      db = N\n      D = [N] * (N + 1)\n      R = [N] * (N + 1)\n      for _ in range(Q):\n            a, b = map(int, input().split())\n            if a == 1: #\u6a2a\u5411\u304d\n                  if b < db:\n                        total -= (rb - 2)\n                        for i in range(b, db): R[i] = rb\n                        db = b\n                  else:\n                        total -= (R[b] - 2)\n            else: #\u7e26\u5411\u304d\n                  if b < rb:\n                        total -= (db - 2)\n                        for i in range(b, rb): D[i] = db\n                        rb = b\n                  else:\n                        total -= (D[b] - 2)\n\n      print(total)\n\n      return 0\n\ndef __starting_point():\n      solve() \n__starting_point()"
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
