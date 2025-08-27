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
        _SRC = "import itertools\nn = int(input())\nl = [list(map(int,input().split())) for _ in range(n)]\n\ndef factorization(n):\n    if n == 1:\n        return 1\n    return n * factorization(n-1)\n\nsize = factorization(n)\na = list(itertools.permutations(l,n))\ntotal = 0\nfor i in range(size):\n    for j in range(n-1):\n        x1 = a[i][j][0]\n        x2 = a[i][j+1][0]\n        y1 = a[i][j][1]\n        y2 = a[i][j+1][1]\n        x_total = (x1-x2)**2\n        y_total = (y1-y2)**2\n        total += (x_total + y_total)**.5\nprint(total/size)"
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
