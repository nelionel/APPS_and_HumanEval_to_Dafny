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
        _SRC = "a, d = list(map(float, input().split()))\nn = int(input())\n\ndef coordinates(s):\n    if s <= a:\n        return (s, 0)\n    elif s <= 2*a:\n        return (a, s-a)\n    elif s <= 3*a:\n        return (3*a - s, a)\n    else:\n        return (0, 4*a - s)\n\nfor i in range(1, n+1):\n    print(\"%f %f\" % coordinates(i*d % (4*a)))\n"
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
