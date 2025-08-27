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
        _SRC = "#Bhargey Mehta (Sophomore)\n#DA-IICT, Gandhinagar\nimport sys, math, queue\n#sys.stdin = open(\"input.txt\", \"r\")\nMOD = 10**9+7\n\nn = int(input())\np = []\nfor i in range(n):\n    x, y = map(int, input().split())\n    p.append((x, y))\n\nd = {}\n\nfor i in range(n):\n    x1, y1 = p[i]\n    for j in range(i+1, n):\n        x2, y2 = p[j]\n        if x1 != x2:  \n            m = (y2-y1)/(x2-x1)\n            c = (y1*x2-x1*y2)/(x2-x1)\n        else:\n            m = 10**10\n            c = x1\n        if m in d:\n            if c in d[m]:\n                d[m][c] += 1\n            else:\n                d[m][c] = 1\n        else:\n            d[m] = {c: 1}\n\np = []\nfor m in d:\n    p.append(len(d[m]))\ns = sum(p)\nans = 0\nfor x in p:\n    ans += x*(s-x)\nprint(ans//2)"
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
