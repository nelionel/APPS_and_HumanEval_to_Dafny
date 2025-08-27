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
        _SRC = "h,w = map(int, input().split())\ncell = []\n\nfor i in range(h):\n    row = list(input())\n    if row != [\".\"]*w:\n        cell.append(row)\n\ncounter = []\nfor i in range(w):\n    flag = 0\n    for j in range(len(cell)):\n        if cell[j][i] == \"#\":\n            flag = 1\n            break\n    if flag == 1:\n            counter.append(i)\n\nfor a in cell:\n    ans = ''\n    for i in counter:\n        ans = ans + a[i]\n    print(ans)"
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
