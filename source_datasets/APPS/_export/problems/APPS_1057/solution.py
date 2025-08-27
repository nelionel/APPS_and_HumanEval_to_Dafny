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
        _SRC = "input()\ns = input()\nr1 = 1\nf = s[0]\nfor c in s:\n\tif c != f:\n\t\tbreak\n\tr1 += 1\nr2 = 1\np = s[-1]\nfor c in s[::-1]:\n\tif c != p:\n\t\tbreak\n\tr2 += 1\nif f == p:\n\tprint((r1 * r2) % 998244353)\nelse:\n\tprint((r1 + r2 - 1) % 998244353)\n"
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
