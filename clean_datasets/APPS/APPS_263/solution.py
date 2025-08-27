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
        _SRC = "from math import ceil\n\nn = int(input())\nm = int(input())\n\nbs = []\nfor _ in range(n):\n    bs.append(int(input()))\n\nb = max(bs)\ntotal = sum(bs) + m\n\nmaximum = b + m\nif total <= b * n:\n    minimum = b\nelse:\n    minimum = int(ceil(total / n))\n\nprint(minimum, maximum)\n"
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
