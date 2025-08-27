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
        _SRC = "r, c = list(map(int, input().split()))\nls = [[c for c in input()] for i in range(r)]\nfor i in range(r):\n    dead = False\n    for j in range(c):\n        if ls[i][j] == 'W':\n            if i != 0 and ls[i - 1][j] == 'S': dead = True\n            if i != r - 1 and ls[i + 1][j] == 'S': dead = True\n            if j != 0 and ls[i][j - 1] == 'S': dead = True\n            if j != c - 1 and ls[i][j + 1] == 'S': dead = True\n            if dead: \n                break\n        elif ls[i][j] == '.':\n            ls[i][j] = 'D'\n    if dead:\n        print(\"No\")\n        break\nelse:\n    print(\"Yes\")\n    for i in range(r):\n        print(''.join(ls[i]))\n\n"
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
