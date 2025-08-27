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
        _SRC = "import sys\nfrom copy import copy\n\ninput = sys.stdin.readline\n\nn = int(input())\nl = [int(a) for a in input().split()]\nx = []\nfor i in range(0, 20):\n    res = 0\n    for a in l:\n        if a & (1 << i):\n            res += 1\n    x.append(res)\n\nres = 0\nfor i in range(n):\n    a = 0\n    for j in range(20):\n        if i < x[j]:\n            a += (1 << j)\n    res += a ** 2\nprint(res)"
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
