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
        _SRC = "n = int(input())\nT = []\nfor i in range(n):\n    x, y = map(int, input().split())\n    T.append([x, y])\nP = []\nfor i in range(n):\n    for j in range(i + 1, n):\n        x1, y1 = T[i]\n        x2, y2 = T[j]\n        a = y2 - y1\n        b = x1 - x2\n        c = -(a * x1 + b * y1)\n        P.append([a, b, c])\nconst = 10 ** 10 + 3\ncnt = 0\nnewP = []\nvisit = []\nfor a, b, c in P:\n    if a != 0:\n        if [1, b / a, c / a] not in visit:\n            newP.append([1, b / a, c / a])\n            visit.append([1, b / a, c / a])\n    else:\n        if [0, 1, c / b] not in visit:\n            newP.append([0, 1, c / b])\n            visit.append([0, 1, c / b])\nP = newP\nfor i in range(len(P)):\n    for j in range(i + 1, len(P)):\n        a1, b1, c1 = P[i]\n        a2, b2, c2 = P[j]\n        if a1 * b2 == a2 * b1:\n            pass\n        else:\n            x = (b1 * c2 - b2 * c1) / (a1 * b2 - b1 * a2)\n            y = (c1 * a2 - a1 * c2) / (a1 * b2 - b1 * a2)\n            cnt += 1\nprint(cnt)"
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
