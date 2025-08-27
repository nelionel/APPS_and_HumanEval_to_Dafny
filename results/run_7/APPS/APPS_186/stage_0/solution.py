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
        _SRC = "n, m = list(map(int, input().split()))\n\nstart = 0\nend = 10**10\nwhile (end - start > 1):\n    mid = (end + start) // 2\n    two = mid // 2 - mid // 6\n    three = mid // 3 - mid // 6\n    six = mid // 6\n\n    nn = n\n    mm = m\n\n    nn -= two\n    mm -= three\n    nn = max(nn, 0)\n    mm = max(mm, 0)\n    if (six >= nn + mm):\n        end = mid\n    else:\n        start = mid\nprint(end)\n"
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
