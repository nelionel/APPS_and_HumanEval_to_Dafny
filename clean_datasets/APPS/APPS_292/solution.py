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
        _SRC = "h, n = list(map(int, input().split()))\nc, m = 0, 2 ** h\nr = 0\nwhile m > 1:\n    if c == 0:\n        if n > m // 2:\n            r += m - 1\n            n -= m // 2\n            c = 1 - c\n    else:\n        if n > m // 2:\n            n -= m // 2\n        else:\n            r += m - 1\n            c = 1 - c\n    c = 1 - c\n    r += 1\n    m //= 2\n    #print(c, m, r, n)\nprint(r)\n"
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
