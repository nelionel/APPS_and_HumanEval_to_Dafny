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
        _SRC = "import sys\nn = int(input())\na = input()\nb = input()\nl = 0\nc = [[0 for j in range(26)] for i in range(26)]\nfor i in range(n):\n    if a[i] != b[i]:\n        l += 1\n        c[ord(a[i]) - ord('a')][ord(b[i]) - ord('a')] = i+1\n\nfor i in range(26):\n    for j in range(26):\n        if i == j or c[i][j] == 0 or c[j][i] == 0:\n            continue\n        print(l-2)\n        print(c[i][j], c[j][i])\n        return\nfor i in range(26):\n    for j in range(26):\n        if i == j or c[i][j] == 0 or max(c[j]) == 0:\n            continue\n        print(l-1)\n        print(c[i][j], end=' ')\n        for k in range(26):\n            if c[j][k] > 0:\n                print(c[j][k])\n        return\nprint(l)\nprint(-1, -1)\n"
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
