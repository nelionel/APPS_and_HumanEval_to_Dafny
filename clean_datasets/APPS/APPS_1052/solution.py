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
        _SRC = "import sys\n\nn, k = (int(i) for i in input().split())\n\nff = [1] * (n + 1)\n\nfor i in range(1, n + 1) :\n\tff[i] = ff[i - 1] * i\n\ndd = [0] * (n + 1)\n\ndd[1] = 0\ndd[2] = 1\n\nfor i in range(3, n + 1) :\n\tdd[i] = (i - 1) * (dd[i - 1] + dd[i - 2])\n\t\nans = ff[n]\n\nfor i in range(n - k) :\n\tc = ff[n] // ff[n - i]\n\tc = c // ff[i]\n\tc = c * dd[n - i]\n\t\n\tans -= c\n\nprint(ans)"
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
