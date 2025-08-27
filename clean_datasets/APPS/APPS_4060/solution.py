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
        _SRC = "def ii():\n    return int(input())\ndef mi():\n    return list(map(int, input().split()))\ndef li():\n    return list(mi())\n\nn = ii()\ns = input().strip()\na = [0] * (n + 1)\nm = [0] * (n + 1)\nfor i in range(n):\n    a[i] = a[i - 1] + (1 if s[i] == '(' else -1)\n    m[i] = min(m[i - 1], a[i])\n\nans = 0\nmm = a[n - 1]\nfor j in range(n - 1, -1, -1):\n    mm = min(mm, a[j])\n    if s[j] == '(':\n        if a[n - 1] == 2 and mm == 2 and m[j - 1] >= 0:\n            ans += 1\n    else:\n        if a[n - 1] == -2 and mm == -2 and m[j - 1] >= 0:\n            ans += 1\n\nprint(ans)\n"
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
