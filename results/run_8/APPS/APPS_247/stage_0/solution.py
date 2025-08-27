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
        _SRC = "n = int(input())\nL = [(0, 0)] * n\nfor i in range(n):\n    t = input().split(' ')\n    a = int(t[0])\n    b = int(t[1])\n    L[i] = (a, b)\nif n <= 4:\n    print(\"YES\")\nelse:\n    b0 = True\n    b1 = True\n    b2 = True\n    L0 = []\n    L1 = []\n    L2 = []\n    for j in range(n):\n        if (L[0][0]-L[1][0])*(L[0][1]-L[j][1])!=(L[0][1]-L[1][1])*(L[0][0]-L[j][0]):\n            L2.append(L[j])\n        if (L[2][0]-L[0][0])*(L[2][1]-L[j][1])!=(L[2][1]-L[0][1])*(L[2][0]-L[j][0]):\n            L1.append(L[j])\n        if (L[2][0]-L[1][0])*(L[2][1]-L[j][1])!=(L[2][1]-L[1][1])*(L[2][0]-L[j][0]):\n            L0.append(L[j])\n    if len(L0) >= 3:\n        for j in range(2, len(L0)):\n            if (L0[0][0]-L0[1][0])*(L0[0][1]-L0[j][1])!=(L0[0][1]-L0[1][1])*(L0[0][0]-L0[j][0]):\n                b0 = False\n    if len(L1) >= 3:\n        for j in range(2, len(L1)):\n            if (L1[0][0]-L1[1][0])*(L1[0][1]-L1[j][1])!=(L1[0][1]-L1[1][1])*(L1[0][0]-L1[j][0]):\n                b1 = False\n    if len(L2) >= 3:\n        for j in range(2, len(L2)):\n            if (L2[0][0]-L2[1][0])*(L2[0][1]-L2[j][1])!=(L2[0][1]-L2[1][1])*(L2[0][0]-L2[j][0]):\n                b2 = False\n    if b0 or b1 or b2:\n        print(\"YES\")\n    else:\n        print(\"NO\")\n"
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
