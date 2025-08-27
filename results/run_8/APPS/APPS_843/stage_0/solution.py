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
        _SRC = "n = int(input())\ns = list([1 if x == '>' else -1 for x in input().strip()])\nd = list(map(int, input().strip().split()))\nb = [False for _ in range(n)]\n\nc = 0\nwhile True:\n    c += s[c] * d[c]\n    if c >= n or c < 0:\n        print('FINITE')\n        return\n    if b[c]:\n        print('INFINITE')\n        return\n    b[c] = True\n"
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
