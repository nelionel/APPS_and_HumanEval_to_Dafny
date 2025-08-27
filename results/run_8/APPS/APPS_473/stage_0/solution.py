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
        _SRC = "s = input()\nt = input()\na, b = int(s[:2]), int(s[3:])\nc, d = int(t[:2]), int(t[3:])\na -= c\nb -= d\nif b < 0:\n    a -= 1\n    b = 60 + b\nif a < 0:\n    a = 24 + a\nif a < 10:\n    print(0, end = '')\nprint(a, ':', end = '', sep = '')\nif b < 10:\n    print(0, end = '')\nprint(b)\n"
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
