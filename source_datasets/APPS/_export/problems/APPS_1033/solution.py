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
        _SRC = "n, k = list(map(int, input().split()))\n\n\ndef get(x):\n    if x <= k:\n        return x * (x + 1) // 2\n    res = k * x - k * (k - 1) // 2\n    sz = x - k - 1\n    if sz % 2 == 0:\n        cnt = sz // 2\n        res += (2 + sz) * cnt // 2\n    else:\n        cnt = sz // 2 + 1\n        res += (1 + sz) * cnt // 2\n    return res\n\n\nl = 0\nr = 10 ** 18\nwhile r - l > 1:\n    m = l + (r - l) // 2\n    if get(m) >= n:\n        r = m\n    else:\n        l = m\n\nprint(r)\n"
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
