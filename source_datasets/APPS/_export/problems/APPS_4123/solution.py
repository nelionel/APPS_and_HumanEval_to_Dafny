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
        _SRC = "n = int(input())\ns = input()\na = [[0] * 26 for _ in range(26)]\nfor i in range(n -1):\n    a[ord(s[i]) - ord('A')][ord(s[i + 1]) - ord('A')] += 1\n\nmx = -1\n\nfor i in range(26):\n    for j in range(26):\n        if a[i][j] > mx:\n            mx = a[i][j]\n            ans = chr(i + ord('A')) + chr(j + ord('A'))\n\nprint(ans)\n"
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
