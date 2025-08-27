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
        _SRC = "a, b, c = sorted(map(int, input().split()))\nif a > 3:\n\tprint('NO')\nelif a == 3:\n\tif b > 3:\n\t\tprint('NO')\n\telif b == 3:\n\t\tif c > 3:\n\t\t\tprint('NO')\n\t\telse:\n\t\t\tprint(\"YES\")\nelif a == 1:\n\tprint('YES')\nelse:\n\tif b == 2:\n\t\tprint('YES')\n\telif b > 4:\n\t\tprint('NO')\n\telif b == 4:\n\t\tif c == 4:\n\t\t\tprint('YES')\n\t\telse:\n\t\t\tprint('NO')\n\telse:\n\t\tprint('NO')"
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
