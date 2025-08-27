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
        _SRC = "s, b = map(int, input().split())\na = list(map(int, input().split()))\nfor i in range(s):\n    a[i] = [a[i], i, None]\nbases = []\nfor i in range(b):\n    d, g = map(int, input().split())\n    bases.append((d, g))\nbases.sort()\na.sort()\nj = 0\ncount = 0\nfor i in range(b):\n    while j < s and a[j][0] < bases[i][0]:\n        a[j][2] = count\n        j += 1\n    if j == s:\n        break\n    count += bases[i][1]\n    if i == b-1:\n        if j < s and a[j][0] >= bases[i][0]:\n            r = j\n            for j in range(r, s):\n                a[j][2] = count\na.sort(key=lambda x: x[1])\na = [x[2] for x in a]\nprint(*a)"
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
