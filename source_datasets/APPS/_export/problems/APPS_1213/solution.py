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
        _SRC = "n, k = map(int, input().split())\ns = input()\n\nleft = k - 1\nright = n - k\nif left < right:\n    print('LEFT\\n' * left, end = '')\n    for i in range(len(s) - 1):\n        c = s[i]\n        print('PRINT', c)\n        print('RIGHT')\n    print('PRINT', s[-1])\nelse:\n    print('RIGHT\\n' * right, end = '')\n    for i in range(len(s) - 1):\n        c = s[-i - 1]\n        print('PRINT', c)\n        print('LEFT')\n    print('PRINT', s[0])    "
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
