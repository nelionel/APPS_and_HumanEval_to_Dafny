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
        _SRC = "load = [int(i) for i in input().split()]\nn = load[0]\nk = load[1]\nprint(k * (6 * n - 1))\nfor i in range(1, n + 1):\n    buff = \"\"\n    buff += str(k * (6 * i - 5)) + ' '\n    buff += str(k * (6 * i - 3)) + ' '\n    buff += str(k * (6 * i - 2)) + ' '\n    buff += str(k * (6 * i - 1)) + ' '\n    print(buff)\n"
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
