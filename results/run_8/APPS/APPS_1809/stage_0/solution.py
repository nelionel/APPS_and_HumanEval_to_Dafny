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
        _SRC = "line = input().split()\nn = int(line[0])\nm = int(line[1])\n\nW = [int(w) for w in input().split()]\nB = [int(b) for b in input().split()]\n\nans = 0\nlst = [0 for i in range(n)]\nfor i in range(m):\n    arr = list(lst)\n    for j in range(i):\n        if B[i - j - 1] == B[i]:\n            break\n        arr[B[i - j - 1] - 1] = 1\n    for i in range(n):\n        if arr[i] == 1:\n            ans += W[i]\nprint(ans)\n            \n"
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
