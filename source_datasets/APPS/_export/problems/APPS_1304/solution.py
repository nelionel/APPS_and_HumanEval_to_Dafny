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
        _SRC = "a = [[None] * 9 for i in range(9)]\n\nfor k in range(3):\n    for i in range(3):\n        sl = input().split()\n        for j in range(3):\n            for l in range(3):\n                a[k * 3 + i][j * 3 + l] = sl[j][l]\n    if k != 2:\n        tmp = input()\n\nx, y = map(int, input().split())\nx -= 1\ny -= 1\n\nbx = x % 3\nby = y % 3\n\nok = False\nfor i in range(bx * 3, bx * 3 + 3):\n    for j in range(by * 3, by * 3 + 3):\n        if a[i][j] == '.':\n            ok = True\n            a[i][j] = '!'\nif not ok:\n    for i in range(9):\n        for j in range(9):\n            if a[i][j] == '.':\n                a[i][j] = '!'\n\nfor k in range(3):\n    for i in range(3):\n        for j in range(3):\n            for l in range(3):\n                print(a[k * 3 + i][j * 3 + l], end=\"\")\n            print(\" \", end=\"\")\n        print()\n    print()"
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
