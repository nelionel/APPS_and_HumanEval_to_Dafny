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
        _SRC = "# for _ in range(1):\nfor _ in range(int(input())):\n    a, b = list(map(int, input().split()))\n    # n = int(input())\n    # arr = list(map(int, input().split()))\n    # s = input()\n    ans = 0\n    for i in range(a - 1):\n        s = input()\n        if s[-1] != 'D':\n            ans += 1\n    s = input()\n    for i in range(b - 1):\n        if s[i] != 'R':\n            ans += 1\n    print(ans)\n"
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
