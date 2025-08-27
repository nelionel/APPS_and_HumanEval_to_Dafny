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
        _SRC = "a, b, x, y = map(int, input().split())\ns = input()\np = []\nfor i in range(a + 1):\n    p.append([0] * (b + 1))\nsum = 0\nfor i in range(len(s)):\n    if p[x][y] == 0:\n        p[x][y] = 1\n        print(1, end = ' ')\n        sum += 1\n    else:\n        print(0, end = ' ')\n    if s[i] == 'U' and x != 1:\n        x -= 1\n    if s[i] == 'D' and x != a:\n        x += 1\n    if s[i] == 'L' and y != 1:\n        y -= 1\n    if s[i] == 'R' and y != b:\n        y += 1\nprint(a * b - sum)\n\n        \n"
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
