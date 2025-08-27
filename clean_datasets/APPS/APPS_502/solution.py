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
        _SRC = "def read_ints():\n\treturn [int(i) for i in input().split()]\n\ncoords = read_ints()\na, b, c = [(coords[i], coords[i + 1]) for i in range(0, len(coords), 2)]\ndef length_sqr(a, b):\n\treturn (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2\n\nif length_sqr(a, b) != length_sqr(b, c):\n\tprint('No')\nelif (c[0] - b[0]) * (b[1] - a[1]) == (c[1] - b[1]) * (b[0] - a[0]):\n\tprint('No')\nelse:\n\tprint('Yes')"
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
