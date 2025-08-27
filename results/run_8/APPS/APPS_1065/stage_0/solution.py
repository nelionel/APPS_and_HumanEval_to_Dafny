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
        _SRC = "n, k, M, D = list(map(int, input().split()))\nans = 0\nfor d in range(1, D + 1):\n    bot = 0\n    top = M + 1\n    while (top > bot + 1):\n        mid = (bot + top) // 2\n        cur = (d - 1) * mid * k;\n        cur += mid;\n        if (cur > n):\n            top = mid;\n        else:\n            bot = mid;\n    ans = max(ans, bot * d)\nprint(ans);\n"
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
