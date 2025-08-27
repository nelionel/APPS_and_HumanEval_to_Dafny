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
        _SRC = "from math import *\n\nh1, h2 = [int(i) for i in input().split()]\na, b = [int(i) for i in input().split()]\na *= 12\nb *= 12\nif a <= b and h2 - h1 > (a // 12 * 8):\n    print(-1)\n    return\nh1 += (a // 12 * 8)\nif h1 >= h2:\n    print(0)\n    return\nday = int(ceil((h2 - h1) / (a - b)))\nprint(day)"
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
