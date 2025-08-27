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
        _SRC = "n, m = list(map(int, input().split()))\na = [list(map(int, input())) for i in range(n)]\n\nignorable = [True] * n\n\nfor i in range(m):\n    cnt = 0\n    for j in range(n):\n        cnt += a[j][i]\n    if cnt == 1:\n        for j in range(n):\n            if a[j][i]:\n                ignorable[j] = False\n\nif any(ignorable):\n    print('YES')\nelse:\n    print('NO')\n"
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
