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
        _SRC = "n = int(input())\narr = ['RGB', 'RBG', 'GRB', 'GBR', 'BRG', 'BGR']\ns = input()\ncnts = []\nfor i in arr:\n    cnt = 0\n    for j in range(len(s)):\n        if s[j] == i[j % 3]:\n            cnt += 1\n    cnts.append(cnt)\nk = cnts.index(max(cnts))\ns = arr[k] * (n // 3 + 1)\ns = s[:n]\nprint(n - max(cnts))\nprint(s)"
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
