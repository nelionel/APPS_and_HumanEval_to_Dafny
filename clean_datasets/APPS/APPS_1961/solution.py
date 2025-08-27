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
        _SRC = "n, m = [int(i) for i in input().split()]\nA = []\nct = []\nfor i in range(n):\n    x = list(input())\n    y = [0]*m\n    A.append(x)\n    ct.append(y)\nok = 1\nfor i in range(n-2):\n    for j in range(m-2):\n        if A[i][j]=='#' and A[i][j+1]=='#' and A[i][j+2]=='#' and A[i+1][j]=='#' and A[i+2][j]=='#' and A[i+2][j+1]=='#' and A[i+2][j+2]=='#' and A[i+1][j+2]=='#':\n            ct[i][j] = 1\n            ct[i][j+1] = 1\n            ct[i][j+2] = 1\n            ct[i+1][j] = 1\n            ct[i+1][j+2] = 1\n            ct[i+2][j] = 1\n            ct[i+2][j+1] = 1\n            ct[i+2][j+2] = 1\n\nxct = 0\nxhs = 0\n\nfor i in range(len(ct)):\n    for j in range(len(ct[i])):\n        if ct[i][j] == 1:\n            xct+=1\n        if A[i][j] == '#':\n            xhs+=1\nif xhs==xct:\n    print('YES')\nelse:\n    print('NO')\n"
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
