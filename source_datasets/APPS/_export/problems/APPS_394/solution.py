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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nans = []\n\nfor k in range(1, n + 1):\n    x = [0] * k\n\n    x[0] = a[0]\n    for i in range(1, k):\n        x[i] = a[i] - a[i - 1]\n\n    ok = True\n    for i in range(k, n):\n        if x[i % k] != a[i] - a[i - 1]:\n            ok = False\n            break\n    if ok:\n        ans.append(k)\n\nprint(len(ans))\nprint(*ans)\n"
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
