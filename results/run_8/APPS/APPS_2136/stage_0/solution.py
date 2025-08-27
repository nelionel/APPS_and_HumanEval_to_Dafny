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
        _SRC = "l = [(1, 0), (0, 1), (-1, -2), (-2, -1)]\nt = int(input())\nfor _ in range(t):\n    n = int(input())\n    s = [input() for _ in range(n)]\n    cnt = 0\n    for x, y in l:\n        if (s[x][y] == '1') ^ (x >= 0):\n            cnt += 1\n    if cnt >= 2:\n        print(4 - cnt)\n        for x, y in l:\n            if (s[x][y] == '1') ^ (x < 0):\n                print(x % n + 1, y % n + 1)\n    else:\n        print(cnt)\n        for x, y in l:\n            if (s[x][y] == '1') ^ (x >= 0):\n                print(x % n + 1, y % n + 1)\n"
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
