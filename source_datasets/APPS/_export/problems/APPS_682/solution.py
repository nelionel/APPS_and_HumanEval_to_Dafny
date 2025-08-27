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
        _SRC = "import math\n\nx1, y1, x2, y2 = map(int, input().split())\nif (x1 == x2) and (y1 == y2):\n    print(0, 0, 0)\nelse:    \n    # ladya\n    if (x1 == x2) or (y1 == y2):\n        l = 1\n    else:\n        l = 2\n    \n    #slon\n    if (abs(x1 - x2) == abs(y1 - y2)):\n        s = 1\n    elif ((x1 + y1) % 2 == (x2 + y2) % 2): \n        s = 2\n    else:\n        s = 0\n\n    #korol\n    k = max(abs(x1 - x2), abs(y1 - y2))\n    print(l, s, k)"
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
