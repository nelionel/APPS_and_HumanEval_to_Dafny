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
        _SRC = "n, m = [int(i) for i in input().split()]\nf = [int(i) for i in input().split()]\nb = [int(i) for i in input().split()]\na = [-1] * 100001\nfor i in range(n):\n\tif a[f[i]] != -1:\n\t\ta[f[i]] = -2\n\telse:\n\t\ta[f[i]] = i\nfor i in b:\n\tif a[i] == -1:\n\t\tprint('Impossible')\n\t\treturn\nfor i in b:\n\tif a[i] == -2:\n\t\tprint('Ambiguity')\n\t\treturn\nprint('Possible')\nfor i in b:\n\tprint(a[i] + 1, end=' ')"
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
