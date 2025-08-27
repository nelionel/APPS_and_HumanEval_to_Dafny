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
        _SRC = "import numpy as np\nN, C = list(map(int, input().split()))\n\nxv = [(0, 0)]\nfor i in range(N):\n    x, v = list(map(float, input().split()))\n    xv.append((x, v))\n\nsumA = np.zeros(N+2, dtype=float)\nsumB = np.zeros(N+2, dtype=float)\n\nxv.sort(key=lambda tup:tup[0])\nxv.append((C,0))\n\nfor i in range(N+1):\n    sumA[i+1] = sumA[i] + xv[i+1][1]\n    sumB[i+1] = sumB[i] + xv[N-i][1]\n\nmaxA = [0]*(N+1)\nmaxB = [0]*(N+1)\nfor i in range(N):\n    if sumA[i+1] < xv[i+1][0]: sumA[i+1] = 0\n    else: sumA[i+1] -= xv[i+1][0]\n    if sumB[i+1] < C - xv[N-i][0]: sumB[i+1] = 0\n    else: sumB[i+1] -= C - xv[N-i][0]\n\n    maxA[i + 1] = maxA[i]\n    if sumA[i+1] > maxA[i]:\n        maxA[i+1] = sumA[i+1]\n    maxB[i + 1] = maxB[i]\n    if sumB[i+1] > maxB[i]:\n        maxB[i+1] = sumB[i+1]\n\nans = 0\nfor i in range(N):\n    #when to turn back?\n    #valB = -xv[i][0] + max(sumB[:N-i+1])\n    valB = -xv[i][0] + maxB[N - i]\n    if valB < 0:\n        ans = max(ans, sumA[i])\n    else:\n        ans = max(ans, sumA[i] + valB)\n\n    #when to turn back?\n    valA = -C+xv[N-i+1][0] + maxA[N-i]\n    if valA < 0:\n        ans = max(ans, sumB[i])\n    else:\n        ans = max(ans, sumB[i] + valA)\n\nprint((int(ans)))\n"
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
