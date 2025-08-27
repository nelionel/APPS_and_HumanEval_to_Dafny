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
        _SRC = "n = int(input())\nxs = list(map(int, input().split()))\nvs = list(map(int, input().split()))\n\nl = 0\nr = max(xs) - min(xs) + 1\nfor i in range(50):\n    m = (r + l) / 2\n    lev = 0\n    prav = 1000000000\n    for j in range(n):\n        prav = min(prav, xs[j] + vs[j] * m)\n        lev = max(lev, xs[j] - vs[j] * m)\n        if prav < lev:\n            break\n    if prav < lev:\n        l = m\n    else:\n        r = m\nprint((l + r) / 2)"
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
