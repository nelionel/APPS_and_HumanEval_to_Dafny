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
        _SRC = "3\n\ndef readln(): return tuple(map(int, input().split()))\n\nn, m, a = readln()\nb = list(sorted(readln()))\np = list(sorted(readln()))\n\nl = ost = 0\nr = min(m, n) + 1\n\nwhile r - l > 1:\n    k = (r + l) // 2\n    s = d = 0\n    for x, y in zip(b[-k:], p[:k]):\n        if x < y:\n            d += y - x\n        s += y\n    if d <= a:\n        l = k\n        ost = max(0, s - a)\n    else:\n        r = k\n\nprint(l, ost)\n"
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
