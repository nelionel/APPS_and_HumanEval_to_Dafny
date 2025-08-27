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
        _SRC = "m = list(map(int, input().split()))\nw = list(map(int, input().split()))\na = [500, 1000, 1500, 2000, 2500]\nv = list(map(int, input().split()))\nans = 0\nfor i in range(len(m)):\n    ans += max(0.3 * a[i], (1 - m[i] / 250) * a[i] - 50 * w[i])\nans += v[0] * 100\nans -= v[1] * 50\nprint(int(ans))\n"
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
