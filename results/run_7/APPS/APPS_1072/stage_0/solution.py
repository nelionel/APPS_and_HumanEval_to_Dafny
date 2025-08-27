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
        _SRC = "line = input().split()\nn = int(line[0])\nm = int(line[1])\n\nlst = [input()]\nsml = []\nfor i in range(n - 1):\n    lst.append(input())\n    sml.append(False)\n\nans = 0\nfor i in range(m):\n    flag = True\n    for j in range(n - 1):\n        flag = flag and ((lst[j][i] <= lst[j + 1][i]) or sml[j])\n    if flag:\n        for j in range(n - 1):\n            if lst[j][i] < lst[j + 1][i]:\n                sml[j] = True\n    else:\n        ans += 1\n\nprint(str(ans))\n"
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
