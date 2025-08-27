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
        _SRC = "n = int(input())\na = input().strip()\nnextl = [-1] * n\nlastr = [-1] * n\nll = -1\nfor i in range(n):\n    if a[i] == \"R\":\n        ll = i\n    if a[i] == \"L\":\n        ll = -1\n    lastr[i] = ll\nnl = -1\nfor i in range(n - 1, -1, -1):\n    if a[i] == \"L\":\n        nl = i\n    if a[i] == \"R\":\n        nl = -1\n    nextl[i] = nl\nans = 0\n#print(lastr)\n#print(nextl)\nfor i in range(n):\n    if nextl[i] == lastr[i] == -1:\n        ans += 1\n    if nextl[i] == -1 or lastr[i] == -1:\n        continue\n    d1 = nextl[i] - i\n    d2 = i - lastr[i]\n    if d1 == d2:\n        ans += 1\nprint(ans)"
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
