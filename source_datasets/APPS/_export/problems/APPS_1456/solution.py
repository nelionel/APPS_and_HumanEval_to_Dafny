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
        _SRC = "import sys\nn = int(input())\ns = [input() for i in range(n)]\na = [[1] * (2 * n) for i in range(2 * n)]\n\nfor i in range(n):\n    for j in range(n):\n        if s[i][j] != 'o':\n            continue\n        for x in range(n):\n            for y in range(n):\n                if s[x][y] == '.':\n                    a[n + x - i][n + y - j] = 0\nfor i in range(n):\n    for j in range(n):\n        if s[i][j] != 'x':\n            continue\n        c = 0\n        for x in range(n):\n            for y in range(n):\n                if s[x][y] == 'o' and a[n + i - x][n + j - y] == 1:\n                    c = 1\n                    break\n            if c == 1:\n                break\n        if c == 0:\n            print('NO')\n            return\nprint('YES')\nfor i in range(1, 2 * n):\n    for j in range(1, 2 * n):\n        if i == n and j == n:\n            print('o', end='')\n        elif a[i][j] == 1:\n            print('x', end='')\n        else:\n            print('.', end='')\n    print('')\n\n"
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
