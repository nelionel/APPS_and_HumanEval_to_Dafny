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
        _SRC = "N, A, B = map(int, input().split())\nX = list(map(int, input().split()))\nX.sort(reverse=True)\nM = sum(X[i] for i in range(A)) / A\nprint(M)\ncntl, cntr = 0, 0\nif X[A-1] == X[N-1]:\n  cntr = N - A\nelse:\n  cntr = A-1\n  while X[A-1] == X[cntr]:\n    cntr += 1\n  cntr -= A\nif X[0] == X[A-1]:\n  cntl = A\nelse:\n  cntl = A-1\n  while X[A-1] == X[cntl]:\n    cntl -= 1\n  cntl = A - 1 - cntl\nF = 0\nc = cntl + cntr\nif cntl == A:\n  t = 1\n  for m in range(A):\n    t *= c - m\n    t //= m + 1\n  for m in range(A, min(B, c)+1):\n    F += t\n    t *= c - m\n    t //= m + 1\n  print(F)\nelse:\n  # calc comb(cntl + cntr, cntl)\n  t = 1\n  for m in range(cntl):\n    t *= c - m\n    t //= m + 1\n  F = t\n  print(F)"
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
