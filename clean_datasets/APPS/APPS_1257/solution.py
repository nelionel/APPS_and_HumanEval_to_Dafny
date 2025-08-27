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
        _SRC = "n, k = map(int, input().split())\nans = [[0 for i in range(n)]for j in range(n)]\ncur = 1\nsum_k = 0\nfor i in range(n):\n    for j in range(k-1):\n        ans[i][j] = cur\n        cur += 1\nfor i in range(n):\n    for j in range(k-1, n):\n        ans[i][j] = cur\n        cur += 1\nfor i in range(n):\n    sum_k += ans[i][k-1]\nprint(sum_k)\nfor i in range(n):\n    for j in range(n):\n        print(ans[i][j], end = ' ')\n    print('')\n\n        \n        \n"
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
