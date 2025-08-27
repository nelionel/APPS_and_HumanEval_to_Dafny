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
        _SRC = "n, m = map(int, input().split())\npole = []\nmetka = []\nfor i in range(n):\n    pole.append([])\n    metka.append([])\n    s = input()\n    for j in range(m):\n        pole[i].append(s[j])\n        if s[j] == '.':\n            metka[i].append(0)\n        else:\n            metka[i].append(1)\nk = 0\nans = []\n\nfor i in range(n):\n    for j in range(m):\n        if pole[i][j] == '*':\n            e = 0\n            while i - e - 1>= 0 and j - e - 1>= 0 and i + e + 1 < n and j + e + 1< m and pole[i - e - 1][j] == '*' and pole[i][j - e - 1] == '*' and pole[i + e + 1][j] == '*' and pole[i][j + e + 1] == '*':\n                e = e + 1\n                metka[i][j] = 0\n                metka[i - e][j] = 0\n                metka[i][j - e] = 0\n                metka[i + e][j] = 0\n                metka[i][j + e] = 0\n            if e != 0:\n                k = k + 1\n                ans.append((i + 1,j + 1, e))\nflag = True\nfor i in range(n):\n    if 1 in metka[i]:\n        flag = False\n        break\nif not flag:\n    print(-1)\nelse:\n    print(k)\n    for i in range(k):\n        print(ans[i][0], ans[i][1], ans[i][2], end='\\n')"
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
