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
        _SRC = "import sys\ns = input().strip()\n\ndef isPalin(n):\n    if n[::-1] == n:\n        return True\n    return False\n\nfor i in range(len(s)+1):\n    for j in \"abcdefghijklmnopqrstuvwxyz\":\n        if isPalin(s[:i] + j + s[i:]):\n            print(s[:i] + j + s[i:])\n            return\n\nprint(\"NA\")\n"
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
