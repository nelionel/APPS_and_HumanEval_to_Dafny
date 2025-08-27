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
        _SRC = "def main():\n\tn = int(input())\n\tk = int(input())\n\tn %= 6\n\ta = [0, 1, 2]\n\tfor i in range(1, n + 1):\n\t\tif (i % 2 == 1):\n\t\t\ta[0], a[1] = a[1], a[0]\n\t\telse:\n\t\t\ta[1], a[2] = a[2], a[1]\n\tprint(a[k])\n\n\nmain()"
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
