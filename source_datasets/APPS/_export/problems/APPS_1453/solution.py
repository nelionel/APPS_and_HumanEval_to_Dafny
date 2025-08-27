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
        _SRC = "n, m = list(map(int, input().split()))\nA = list(map(int, input().split()))\nA.sort()\nans = [0] * n\nprefsum = [0] * m\nprefsum[0] = A[0]\nans[0] = A[0]\nfor i in range(1, n):\n  ans[i] = ans[i - 1] + prefsum[i % m] + A[i]\n  prefsum[i % m] += A[i]\nprint(*ans)\n"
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
