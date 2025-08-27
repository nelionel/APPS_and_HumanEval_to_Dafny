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
        _SRC = "aa=0\na, b, c, d = (list(map(int, input().split(' '))))\n\nl = list(map(int, input().split(' ')))\n\nfor i in range(2**a):\n    k = bin(i)[2:]\n    t = 0\n    k = '0' * (a-len(k)) + k\n    x = []\n    for j in range(a):\n        if k[j] == '1':\n            x.append(l[j])\n            t += 1\n            \n    if t >= 2:\n        if b <= sum(x) <= c and max(x) - min(x) >= d:\n            aa+=1\nprint(aa)\n"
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
