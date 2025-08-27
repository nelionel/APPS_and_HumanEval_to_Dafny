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
        _SRC = "(n, m, k) = list(map(int, input().split(' ')))\nhs = list(map(int, input().split(' ')))\n\nholes = set(hs)\n\npos = 1\n\nfor i in range(k):\n    if pos in holes:\n        break\n    (u, v) = list(map(int, input().split(' ')))\n    if pos == u:\n        pos = v\n    elif pos == v:\n        pos = u\n\nprint(pos)\n\n"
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
