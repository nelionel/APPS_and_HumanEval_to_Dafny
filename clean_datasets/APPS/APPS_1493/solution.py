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
        _SRC = "n, m = map(int, input().split())\n\nfin = [list(input().strip()) for i in range(n)]\nans = [['-' for i in range(m)] for j in range(n)]\n\nfor y in range(n):\n    for x in range(m):\n        if fin[y][x] == '-':\n            continue\n        elif y % 2 == x % 2:\n            ans[y][x] = 'B'\n        else:\n            ans[y][x] = 'W'\nfor row in ans:\n    print(''.join(row))"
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
