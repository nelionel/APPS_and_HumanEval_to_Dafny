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
        _SRC = "(n, k) = map(int, input().split())\na = list(map(int, input().split()))\na.sort()\ncur = 0\nidx = 0\nfor i in range(k):\n\tans = 0\n\twhile idx < n:\n\t\tans = a[idx] - cur\n\t\tidx += 1\n\t\tif ans != 0:\n\t\t\tbreak\n\tprint(ans)\n\tcur += ans"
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
