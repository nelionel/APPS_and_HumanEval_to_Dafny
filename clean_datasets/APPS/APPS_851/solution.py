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
        _SRC = "n, k = map(int, input().split())\ns = input()\nl, r = int(-1), int(n)\n\nwhile r - l > 1:\n    m = (l+r)//2\n    c, p = 1, 0\n    cond = True\n    while p < n and c < k:\n        i = p + m + 1\n        while i >= p and (i >= n or s[i] == '1'):\n            i = i - 1;\n        if (i == p):\n            break\n        c = c + 1\n        p = i\n    cond = cond and (p == n-1)\n    if cond:\n        r = m\n    else:\n        l = m\nprint(int(r))"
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
