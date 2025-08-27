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
        _SRC = "def solve():\n    n = int(input())\n    s = input()\n    k = '-'\n    tr = True\n    for i in s:\n        if k == '-' and i != '-':\n            k = i\n        if i != '-' and k != i:\n            tr = False\n    if tr:\n        print(n)\n        return 0\n    ans = 0\n    for i in range(n):\n        if s[i] == \"-\" or s[i - 1] == '-':\n            ans += 1\n    print(ans)\nfor i in range(int(input())):\n    solve()"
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
