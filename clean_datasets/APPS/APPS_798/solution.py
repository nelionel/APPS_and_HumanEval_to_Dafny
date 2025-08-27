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
        _SRC = "import sys\n\na, b, c = list(map(int, input().split()))\nif c - b + a < 0 or (c - b + a) % 2 == 1:\n    print(\"Impossible\")\n    return\nf = (c - b + a) // 2\ne = b - a + f\nd = a - f\nif d < 0 or f < 0 or e < 0:\n    print(\"Impossible\")\n    return    \nprint(d, e, f)"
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
