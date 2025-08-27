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
        _SRC = "t = int(input())\nfor _ in range(t):\n    n,k = list(map(int,input().split()))\n    a = list(map(int,input().split()))\n    for i in range(60, -1, -1):\n        m = k ** i\n        for j in range(n):\n            if a[j] >= m:\n                a[j] -= m\n                break\n    if all(i == 0 for i in a):\n        print('YES')\n    else:\n        print('NO')\n"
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
