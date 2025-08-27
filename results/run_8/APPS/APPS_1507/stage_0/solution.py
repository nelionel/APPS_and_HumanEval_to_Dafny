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
        _SRC = "n, k = map(int, input().split())\ns = input()\nour = set()\nopened = set()\nfor i in range(ord('A'), ord('Z') + 1):\n    sym = chr(i)\n    if sym in s:\n        our.add(s.rfind(sym))\nfor i in range(len(s)):\n    if s[i] not in opened:\n        opened.add(s[i])\n        k -= 1\n        if k < 0:\n            print('YES')\n            return\n    if i in our:\n        k += 1\nprint('NO')"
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
