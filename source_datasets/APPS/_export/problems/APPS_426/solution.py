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
        _SRC = "n, k = list(map(int, input().split()))\ns = list(input())\nif len(s) == 1 and k:\n\tprint(0)\n\treturn\nif s[0] != '1' and k:\n\tk -= 1\n\ts[0] = '1'\nfor i in range(1, len(s)):\n\tif s[i] != '0' and k:\n\t\ts[i] = '0'\n\t\tk -= 1\n\tif not k:\n\t\tbreak\nprint(''.join(s))\n\n"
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
