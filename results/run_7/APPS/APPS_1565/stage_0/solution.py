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
        _SRC = "l = int(input())\nn = input()\nbest = int(n)\np = (l - 1) // 2\nfor i in range(p, -1, -1):\n\tif (n[i + 1] == '0'):\n\t\tcontinue\n\n\tbest = min(best, int(n[0:(i + 1)]) + int(n[i + 1:]))\n\tbreak\n\np = l // 2\nfor i in range(p, l):\n\tif (n[i] == '0'):\n\t\tcontinue\n\n\tbest = min(best, int(n[0:i]) + int(n[i:]))\n\tbreak\n\nprint(best)"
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
