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
        _SRC = "a = int(input())\nc = list(map(int,input().split()))\nsumm = 0\nfor i in range(a):\n    k = 0\n    k1 = 0\n    s = str(c[i])\n    for x in s:\n        k  = k * 100 + int(x)\n    k1 = k * 10\n    summ += (k + k1) * a\n    summ %= 998244353\nprint(summ)"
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
