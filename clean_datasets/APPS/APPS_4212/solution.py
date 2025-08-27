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
        _SRC = "N, M, Q = map(int, input().split())\nA = []\nfor i in range(Q):\n  A.append(list(map(int, input().split())))\ndef f(B, n):\n  ans = 0\n  if len(B) < N:\n    for i in range(n, M+1):\n      ans = max(ans, f(B+[i], i))\n  else:\n    for j in range(Q):\n      if B[A[j][1]-1] - B[A[j][0]-1] == A[j][2]:\n        ans += A[j][3]\n    return ans\n  return ans\nprint(f([], 1))"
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
