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
        _SRC = "a = int(input())\nAns = []\nA = list(map(int, input().split()))\nfor i in range(a):\n    A[i] = [A[i], -i]\nA.sort()\nfor i in range(a):\n    A[i][1] = -A[i][1]\nfor i in range(int(input())):\n    n, m = map(int, input().split())\n    B = list(A[a - n:])\n    B.sort(key=lambda n: n[1])\n    Ans.append(B[m - 1][0])\nfor an in Ans:\n    print(an)"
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
