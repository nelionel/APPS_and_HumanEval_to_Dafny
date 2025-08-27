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
        _SRC = "n, m = map(int, input().split())\na = [\"\" for _ in range(n)]\nb = [\"\" for _ in range(m)]\nfor i in range(n):\n    a[i] = str(input())\nfor i in range(m):\n    b[i] = str(input())\ndef check(ini_x, ini_y):\n    nonlocal n, m, a, b\n    for x in range(m):\n        for y in range(m):\n            if a[ini_x + x][ini_y + y] != b[x][y]:\n                return False\n    return True\nfor i in range(n - m + 1):\n    for j in range(n - m + 1):\n        if check(i, j):\n            print(\"Yes\")\n            return\nprint(\"No\")"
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
