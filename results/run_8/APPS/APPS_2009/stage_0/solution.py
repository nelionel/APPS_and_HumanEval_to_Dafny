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
        _SRC = "n = int(input())\nr1, c1 = map(int, input().split())\nr2, c2 = map(int, input().split())\na = [['1'] * (n + 2)]\nfor _ in range(n):\n    s = input()\n    d = ['1']\n    for i in s:\n        d.append(i)\n    d.append('1')\n    a.append(d)\na.append(['1'] * (n + 2))\ns = []\nf = []\nq = [[r1, c1]]\nwhile q:\n    x, y = q.pop()\n    a[x][y] = '1'\n    s.append([x, y])\n    if a[x - 1][y] == '0':\n        q.append([x - 1, y])\n    if a[x][y - 1] == '0':\n        q.append([x, y - 1])\n    if a[x + 1][y] == '0':\n        q.append([x + 1, y])\n    if a[x][y + 1] == '0':\n        q.append([x, y + 1])\nif [r2, c2] in s:\n    print(0)\nelse:\n    q = [[r2, c2]]\n    while q:\n        x, y = q.pop()\n        a[x][y] = '1'\n        f.append([x, y])\n        if a[x - 1][y] == '0':\n            q.append([x - 1, y])\n        if a[x][y - 1] == '0':\n            q.append([x, y - 1])\n        if a[x + 1][y] == '0':\n            q.append([x + 1, y])\n        if a[x][y + 1] == '0':\n            q.append([x, y + 1])\n    res = 10**10\n    for i in s:\n        for j in f:\n            res = min(res, (i[0] - j[0])**2 + (i[1] - j[1])**2)\n    print(res)"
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
