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
        _SRC = "n = int(input())\nd = 367\nF = [0 for i in range(d)]\nM = [0 for i in range(d)]\nfor i in range(n):\n    sex, l, r = input().split()\n    l, r = int(l), int(r)\n    if sex == 'F':\n        for j in range(l, r+1): F[j] += 1\n    else:\n        for j in range(l, r+1): M[j] += 1\nprint(2*max(min(F[i], M[i]) for i in range(d)))\n            \n"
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
