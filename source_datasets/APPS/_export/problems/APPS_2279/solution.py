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
        _SRC = "n = int(input())\n\na = []\nfor i in range(2*n - 1):\n    a.append([int(c) for c in input().split()])\n\n\nc = []\nfor i in range(len(a)):\n    for j in range(len(a[i])):\n        c.append([a[i][j], i+1, j])\n\nc.sort(reverse=True)\nused = set()\nres = [0]*2*n\nfor cc in c:\n    if not cc[1] in used and not cc[2] in used:\n        res[cc[1]] = cc[2] + 1\n        res[cc[2]] = cc[1] + 1\n        used.add(cc[1])\n        used.add(cc[2])\n\nprint(' '.join(str(r) for r in res))\n"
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
