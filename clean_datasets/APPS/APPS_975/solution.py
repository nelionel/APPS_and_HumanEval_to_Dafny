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
        _SRC = "n = int(input())\na = list(input())\nb = list(input())\na = [int(i) for i in a]\nb = [int(i) for i in b]\na.sort()\nb.sort()\nc = a[::]\nd = b[::]\nans1 = 0\nans2 = 0\nfor i in a:\n    for j in range(len(b)):\n        if b[j] > i:\n            del b[j]\n            ans2 += 1\n            break\nfor i in c:\n    for j in range(len(d)):\n        if d[j] >= i:\n            del d[j]\n            break\n    else:\n        ans1 += 1\n\nprint(ans1)\nprint(ans2)"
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
