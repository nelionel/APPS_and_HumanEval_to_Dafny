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
        _SRC = "__author__ = 'Pavel Mavrin'\n\nn, m = [int(x) for x in input().split()]\na = []\nfor i in range(m):\n    a.append([int(x) - 1 for x in input().split()])\n\na.sort(key=lambda x: x[0] * n + x[1])\na.append([n - 1, n])\n\nd = [[0, 1]]\nr = 0\ni = 0\nwhile i < len(a):\n    if a[i][0] == r:\n        dd = []\n        j = 0\n        while i < len(a) and a[i][0] == r and j < len(d):\n            if a[i][1] < d[j][0]:\n                i += 1\n            elif a[i][1] == d[j][0]:\n                d[j][0] += 1\n                if d[j][0] >= d[j][1]:\n                    j += 1\n                i += 1\n            else:\n                dd.append([d[j][0], a[i][1]])\n                d[j][0] = a[i][1] + 1\n                while j < len(d) and d[j][1] <= a[i][1] + 1:\n                    j += 1\n                if j < len(d):\n                    d[j][0] = max(d[j][0], a[i][1] + 1)\n        if j < len(d):\n            dd.append([d[j][0], n])\n        while i < len(a) and (a[i][0] == r):\n            i += 1\n        d = dd\n        r += 1\n        if len(d) == 0:\n            break\n    else:\n        r = a[i][0]\n        d = [[d[0][0], n]]\n    #print(r, i, d)\n\nif len(d) == 0 or d[len(d) - 1][1] < n:\n    print(-1)\nelse:\n    print(2 * (n - 1))\n\n\n\n\n\n\n\n\n\n\n\n\n"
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
