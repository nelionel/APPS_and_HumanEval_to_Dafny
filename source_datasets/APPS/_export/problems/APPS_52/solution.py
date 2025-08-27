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
        _SRC = "n = int(input())\nres = set()\nfor r in range(100):\n    a = 1\n    b = 2**(r + 1) - 3\n    c = -2 * n\n    d = b * b - 4 * a * c\n    if d < 0:\n        continue\n    le = 0\n    ri = d\n    while le < ri:\n        c = (le + ri) // 2\n        if c * c < d:\n            le = c + 1\n        else:\n            ri = c\n    if le * le == d:\n        if (-b - le) % 4 == 2 and -b - le > 0:\n            res.add((-b - le) // 2 * 2**r)\n        if (-b + le) % 4 == 2 and -b + le > 0:\n            res.add((-b + le) // 2 * 2**r)\nfor i in sorted(list(res)):\n    print(i)\nif not list(res):\n    print(-1)\n"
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
