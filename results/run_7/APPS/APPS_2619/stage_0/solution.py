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
        _SRC = "import sys\n\n\ndef main():\n    n, q, c = list(map(int, sys.stdin.readline().split()))\n    a = []\n    c += 1\n    for i in range(c):\n        t = []\n        for j in range(102):\n            t.append([0] * 102)\n        a.append(t)\n\n    for i in range(n):\n        x, y, s = list(map(int, sys.stdin.readline().split()))\n        for j in range(c):\n            a[j][x][y] += s\n            s += 1\n            if s >= c:\n                s = 0\n\n    for k in range(c):\n        for i in range(102):\n            for j in range(1, 102):\n                a[k][i][j] += a[k][i][j - 1]\n\n    alans = [0] * q\n    for i in range(q):\n        t, x1, y1, x2, y2 = list(map(int, sys.stdin.readline().split()))\n        ans = 0\n        t = t % c\n        for j in range(x1, x2 + 1):\n            ans += a[t][j][y2] - a[t][j][y1 - 1]\n\n        alans[i] = str(ans)\n    print(\"\\n\".join(alans))\n\n\nmain()\n"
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
