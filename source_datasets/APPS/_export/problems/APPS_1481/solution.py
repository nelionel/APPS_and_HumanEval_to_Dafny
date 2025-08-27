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
        _SRC = "n = int(input())\ns = []\nfor i in range(n):\n    s.append(input())\nnew = [[0] * n for i in range(n)]\nfor i in range(n):\n    for j in range(n):\n        if s[i][j] == 'o':\n            new[i][j] = 1\nflag = True\nfor i in range(n):\n    for j in range(n):\n        s = 0\n        if i > 0 and new[i - 1][j] == 1:\n            s += 1\n        if i < n - 1 and new[i + 1][j] == 1:\n            s += 1\n        if j > 0 and new[i][j - 1] == 1:\n            s += 1\n        if j < n - 1 and new[i][j + 1] == 1:\n            s += 1\n        if s % 2 == 1:\n            flag = False\n            break\nif flag:\n    print(\"YES\")\nelse:\n    print(\"NO\")"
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
