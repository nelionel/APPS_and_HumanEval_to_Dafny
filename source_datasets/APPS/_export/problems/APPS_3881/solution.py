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
        _SRC = "n, q = list(map(int, input().split()))\ngo = dict()\nfor i in range(q):\n    fr, to = input().split()\n    go[fr] = to\n\nans = 0\n\nfor i in range(6 ** n):\n    cur = i\n    s = ''\n    for j in range(n):\n        s += chr(ord('a') + (cur % 6))\n        cur //= 6\n\n    while len(s) > 1:\n        fr = s[:2]\n        if fr not in go:\n            break\n        s = go[fr] + s[2:]\n\n    if s == 'a':\n        ans += 1\n\nprint(ans)\n"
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
