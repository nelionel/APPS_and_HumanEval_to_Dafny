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
        _SRC = "n = int(input())\nc1 = n\nc2 = (n * (n-1)) // 2\nc3 = (n * (n-1) * (n-2)) // (2*3)\nc4 = (n * (n-1) * (n-2) * (n-3)) // (2*3*4)\nc5 = (n * (n-1) * (n-2) * (n-3) * (n-4)) // (2*3*4*5)\nw1 = 0\nw1 += c1\nw1 += c2 * 2\nw1 += c3 \nw2 = 0\nw2 += c1\nw2 += c2 * 4\nw2 += c3 * 6\nw2 += c4 * 4\nw2 += c5\nprint(w1*w2)"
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
