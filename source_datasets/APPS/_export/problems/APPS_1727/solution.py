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
        _SRC = "n = int(input())\np = -float(\"INF\")\nans = 1\nA = []\nfor i in range(n) :\n    x, h = list(map(int, input().split()))\n    A.append([x,h])\nfor i in range(n-1) :\n    x, h = A[i]\n    if x-h > p :\n        ans += 1\n        p = x\n    elif x+h < A[i+1][0] :\n        ans += 1\n        p = x+h\n    else :\n        p = x\nprint(ans)\n"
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
