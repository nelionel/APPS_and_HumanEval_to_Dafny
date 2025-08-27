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
        _SRC = "n, m, k = list(map(int, input().split()))\na = [[0] * m for x in range(n)]\ns = []\ncount = 0\nfor i in range(n):\n    s.append(input())\nfor i in range(n):\n    y = 0\n    for j in range(m):\n        if s[i][j] == \".\":\n            if(a[i][j] + 1 >= k and k > 1):\n                count += 1\n            y +=1\n            if y >= k:\n                count += 1\n            if i + 1 < n:\n                a[i + 1][j] = a[i][j] + 1\n        else:\n            y = 0\n            \nprint(count)\n"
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
