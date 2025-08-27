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
        _SRC = "m = 1000000007\nn = int(input())\na = map(int, input().split())\nt1, t2 = 0, 0\nfor i in a:\n\tif i == 1:\n\t\tt1 += 1\n\telse:\n\t\tt2 += 1\na = [1, 2]\nfor i in range(3, t1+1):\n\ta = a[::-1]\n\ta[1] = (a[0]+(i-1)*a[1])%m\nif not t1 or t1 == 1:\n\ta[1] = 1\nfor i in range(t1+1, n+1):\n\ta[1] = a[1]*i%m\nprint(a[1])"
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
