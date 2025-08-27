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
        _SRC = "h, w = list(map(int, input().split()))\nA = []\n\nfor i in range(h):\n    line = list(map(int, input().split()))\n    A.append(line)\n\nfor i in range(h):\n    line = list(map(int, input().split()))\n    for j, num in enumerate(line):\n        A[i][j] = abs(A[i][j] - num)\n\nconst = 6400\nmask = 1 << const\nDP = [0]*w\nDP[0] = mask >> A[0][0]\n\n\ndef slide_down(y, x):\n    bit = DP[x]\n    delta = A[y+1][x]\n    new1 = bit << delta\n    new2 = bit >> delta\n    DP[x] = new1 | new2\n\n\ndef slide_right(y, x):\n    bit = DP[x]\n    delta = A[y][x+1]\n    new1 = bit << delta\n    new2 = bit >> delta\n    DP[x+1] |= new1 | new2\n\n\nfor y in range(h):\n    for x in range(w):\n        if x < w-1:\n            slide_right(y, x)\n        if y < h-1:\n            slide_down(y, x)\n\npattern = DP[w-1]\nfor i in range(81):\n    if (pattern >> const+i) & 1 or (pattern >> const-i) & 1:\n        print(i)\n        return\n"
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
