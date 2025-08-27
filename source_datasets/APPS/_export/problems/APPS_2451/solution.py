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
        _SRC = "n, h, a, b, k = map(int, input().split())\nfor i in range(k):\n    t1, f1, t2, f2 = map(int, input().split())\n    if t1 == t2:\n        print(abs(f1 - f2))\n    elif f1 >= a and f1 <= b:\n        print(abs(t2 - t1) + abs(f2 - f1))\n    elif f1 < a:\n        print(abs(a - f1) + abs(t2 - t1) + abs(f2 - a))\n    elif f1 > b:\n        print(abs(b - f1) + abs(t2 - t1) + abs(f2 - b))"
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
