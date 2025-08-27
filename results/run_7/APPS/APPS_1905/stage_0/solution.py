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
        _SRC = "nmq = input().split(' ')\nn, m, q = int(nmq[0]), int(nmq[1]), int(nmq[2])\nmt = []\nfor i in range(0, n):\n    mt.append([])\n    for j in range(0, m):\n        mt[-1].append((i, j))\nres = []\nfor i in range(0, n):\n    res.append([])\n    for j in range(0, m):\n        res[-1].append(0)\nfor i in range(0, q):\n    ins = input().split(' ')\n    if ins[0] == '1':\n        r = int(ins[1]) - 1\n        b = mt[r][0]\n        for j in range(0, m-1):\n            mt[r][j] = mt[r][j+1]\n        mt[r][m-1] = b\n    if ins[0] == '2':\n        c = int(ins[1]) - 1\n        b = mt[0][c]\n        for j in range(0, n-1):\n            mt[j][c] = mt[j+1][c]\n        mt[n-1][c] = b\n    if ins[0] == '3':\n        r = int(ins[1]) - 1\n        c = int(ins[2]) - 1\n        x = int(ins[3])\n        p = mt[r][c]\n        res[p[0]][p[1]] = x\nfor i in range(0, n):\n    for j in range(0, m-1):\n        print(res[i][j],' ', end='')\n    print(res[i][-1])\n    \n"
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
