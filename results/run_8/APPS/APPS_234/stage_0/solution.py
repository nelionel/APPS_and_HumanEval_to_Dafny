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
        _SRC = "r, c = list(map(int, input().split()))\n\nb = [list(input()) for i in range(r)]\nfor y in range(r):\n    for x in range(c):\n        if b[y][x] == '.':\n            b[y][x] = '0'\n\nok = True\nfor Y in range(r):\n    for X in range(c):\n        if not b[Y][X].isdigit():\n            continue\n        p = 0\n        for dy in range(-1, 2):\n            for dx in range(-1, 2):\n                y = Y + dy\n                x = X + dx\n                if 0 <= y < r and 0 <= x < c:\n                    p += b[y][x] == '*'\n        if p != int(b[Y][X]):\n            ok = False\n\nprint([\"NO\", \"YES\"][ok])\n"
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
