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
        _SRC = "n = int(input())\n\nb = list(map(int, input().split()))\na1 = [0]\na2 = [b[0]]\n\nfor x in b[1:]:\n\tnew_a = a1[-1]\n\tif x - new_a > a2[-1]:\n\t\tnew_a = x - a2[-1]\n\tnew_a2 = x - new_a\n\ta1.append(new_a)\n\ta2.append(new_a2)\nprint(*(a1+a2[::-1]))"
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
