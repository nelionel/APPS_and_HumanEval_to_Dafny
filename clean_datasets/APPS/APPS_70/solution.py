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
        _SRC = "s = input().split()\nk = int(s[1])\ns = s[0]\nif s.count('0') < k:\n    if s.count('0') > 0:\n        print(len(s) - 1)\n    else:\n        print(len(s))\n    return\nhave = 0\nits = 0\nfor i in range(len(s) - 1, -1, -1):\n    its += 1\n    if s[i] == '0':\n        have += 1\n    if have == k:\n        print(its - have)\n        return"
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
