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
        _SRC = "n, m, k = map(int, input().split())\ns = 'U' * (n - 1)\ns += 'L' * (m - 1)\nfor i in range(n):\n    if (i % 2 == 0):\n        s += 'R' * (m - 1)\n    else:\n        s += 'L' * (m - 1)\n    if i != n - 1:\n        s += 'D'\nprint(len(s))\nprint(s)"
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
