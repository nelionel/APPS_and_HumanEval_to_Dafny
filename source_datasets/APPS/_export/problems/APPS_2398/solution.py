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
        _SRC = "from math import *\nfor t in range(int(input())):\n    a, b, c, d = map(int, input().split())\n    x, y, x1, y1, x2, y2 = map(int, input().split())\n    x += b - a\n    y += d - c\n    if (x < x1 or x > x2 or y < y1 or y > y2):\n        print(\"No\")\n        continue\n    if x1 == x2 and x1 == x and (a != 0 or b != 0):\n        print(\"No\")\n        continue\n    if y1 == y2 and y1 == y and (c != 0 or d != 0):\n        print(\"No\")\n        continue\n    print(\"Yes\")"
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
