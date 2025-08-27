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
        _SRC = "N=int(input())\nA=list(map(int,input().split()))\n\nSUM=abs(A[0])\nfor i in range(N):\n  if i < N-1:\n    SUM += abs(A[i+1]-A[i])\n  else:\n    SUM += abs(0-A[i])\n\nnow=0\nfor i in range(N):\n  if i != N-1:\n    diff = abs(A[i+1]-now)-abs(A[i]-now)-abs(A[i+1]-A[i])\n    now = A[i]\n  else:\n    diff = abs(0-now)-abs(A[i]-now)-abs(0-A[i])\n  print(SUM + diff)"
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
