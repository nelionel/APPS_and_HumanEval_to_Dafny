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
        _SRC = "def solve():\n    n = int(input())\n    if n % 3 == 0:\n        print(n//3,0,0)\n        return 0\n    if n % 3 == 1:\n        if n < 7:\n            print(-1)\n        else:\n            print((n-7)//3, 0, 1)\n        return 0\n    if n < 5:\n        print(-1)\n        return 0\n    print((n-5)//3, 1, 0)\nfor i in range(int(input())):\n    solve()"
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
