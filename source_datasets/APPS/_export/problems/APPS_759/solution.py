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
        _SRC = "from math import ceil\n\nhh, mm = [int(x) for x in input().split()]\n\nh, d, c, n = [int(x) for x in input().split()]\n\ncost = 0.8 * c if hh >= 20 else c\n\nres = int(ceil(h / n)) * cost\n\nif hh < 20:\n    diff = (20 - hh) * 60 - mm\n    diff *= d\n    h += diff\n    res = min(res, int(ceil(h / n)) * 0.8 * c)\n    \nprint(res)\n"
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
