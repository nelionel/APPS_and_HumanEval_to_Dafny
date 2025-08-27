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
        _SRC = "n, m = map(int, input().split())\nmatr = [list(map(int, input().split())) for _ in range(n)]\n\nfor i, st in enumerate(matr):\n    for j, elem in enumerate(st):\n        if matr[~i][~j] == 0:\n            matr[~i][~j] = min(matr[~i + 1][~j], matr[~i][~j + 1]) - 1\n\n# print(*matr, sep='\\n')\n\nfor i, st in enumerate(matr):\n    for j, elem in enumerate(st):\n        if i != 0 and j != 0:\n            if matr[i][j] <= max(matr[i - 1][j], matr[i][j - 1]):\n                print('-1')\n                return\n        elif i == 0 and j != 0:\n            if matr[i][j] <= matr[i][j - 1]:\n                print('-1')\n                return\n        elif i != 0 and j == 0:\n            if matr[i][j] <= matr[i - 1][j]:\n                print('-1')\n                return\nprint(sum(sum(l) for l in matr))"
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
