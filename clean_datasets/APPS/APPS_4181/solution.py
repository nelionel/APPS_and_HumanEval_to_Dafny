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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\nCreated on Thu Sep 10 11:20:10 2020\n\n@author: liang\n\"\"\"\n\nN = int(input())\nA = [int(i) for i in input().split()]\nB = [int(i) for i in input().split()]\n\nans = 0\nfor i in range(N):\n    ans += min(B[i], A[i]+A[i+1])\n    if B[i] > A[i]:\n        A[i+1] -= B[i] - A[i]\n    if A[i+1] < 0:\n        A[i+1] = 0\nprint(ans)"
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
