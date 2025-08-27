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
        _SRC = "n = int(input())\na = [tuple(map(int, input().split())) for _ in range(n)]\ns = {a[q]: q+1 for q in range(n)}\na.sort()\nq, q1 = 0, 1\nd, d1, d2 = [[[a[0]]]], [], []\nwhile q1 < n:\n    while q1 < n and a[q][0] == a[q1][0]:\n        while q1 < n and a[q][1] == a[q1][1]:\n            d[-1][-1].append(a[q1])\n            q1 += 1\n        if q1 < n and a[q][0] == a[q1][0]:\n            d[-1].append([a[q1]])\n            q = q1\n            q1 += 1\n    if q1 < n:\n        d.append([[a[q1]]])\n        q = q1\n        q1 += 1\nfor q in range(len(d)):\n    for q1 in range(len(d[q])):\n        for q2 in range(1, len(d[q][q1]), 2):\n            print(s[d[q][q1][q2-1]], s[d[q][q1][q2]])\n        if len(d[q][q1]) % 2 == 1:\n            d[q][q1] = d[q][q1][-1]\n        else:\n            d[q][q1] = -1\nfor q in range(len(d)):\n    d1.append([])\n    for q1 in range(len(d[q])):\n        if d[q][q1] != -1:\n            d1[-1].append(d[q][q1])\nfor q in range(len(d1)):\n    for q1 in range(1, len(d1[q]), 2):\n        print(s[d1[q][q1-1]], s[d1[q][q1]])\n    if len(d1[q]) % 2 == 1:\n        d2.append(d1[q][-1])\nfor q in range(1, len(d2), 2):\n    print(s[d2[q-1]], s[d2[q]])\n"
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
