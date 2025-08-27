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
        _SRC = "def cons(l):\n    m = 0\n    res = 0\n    for v in l:\n        if v:\n            res += 1\n            if res > m:\n                m = res\n        else:\n            res = 0\n    return m\n\nn, m, q = list(map(int, input().split()))\ngrid = []\ncurr = [0] * n\nfor i in range(n):\n    grid.append(list(map(int, input().split())))\n    curr[i] = cons(grid[i])\n\nfor _ in range(q):\n    i, j = list(map(int, input().split()))\n    i -= 1\n    j -= 1\n    grid[i][j] = 0 if grid[i][j] else 1\n    curr[i] = cons(grid[i])\n    print(max(curr))\n"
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
