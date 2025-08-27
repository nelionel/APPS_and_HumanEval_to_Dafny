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
        _SRC = "def solve():\n    s = input()\n    pm = 0\n    cur = 0\n    ans = len(s)\n    for i in range(len(s)):\n        if s[i] == '+':\n            cur += 1\n        else:\n            cur -= 1\n            if cur < pm:\n                pm = cur\n                ans += i + 1\n    print(ans)\nt = int(input())\nfor _ in range(t):\n    solve()"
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
