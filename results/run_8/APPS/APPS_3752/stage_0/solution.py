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
        _SRC = "def f(x):\n    res = (x // k1) * val\n    e = x % k1\n    if e <= k:\n        res += e\n    else:\n        res += k + (e - k) / 2\n    return res\n\nk, d, t = map(int, input().split())\nc = (k - 1) // d + 1\nk1 = c * d\nrem = -k % d\nval = k + rem / 2\nl = 0\nr = 1e50\nfor i in range(500):\n    m = (l + r) / 2\n    if f(m) >= t:\n        r = m\n    else:\n        l = m\nprint('%.10f' % r)"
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
