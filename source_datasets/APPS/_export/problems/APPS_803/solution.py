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
        _SRC = "n = int(input())\ns = list(input())\nsit = 0\nfor i in range(n):\n    if s[i] == 'x':\n        sit += 1\nans = 0\ni = 0\nwhile i < n and sit < n - sit:\n    if s[i] == 'X':\n        sit += 1\n        ans += 1\n        s[i] = 'x'\n    i += 1\ni = 0\nwhile i < n and sit > n - sit:\n    if s[i] == 'x':\n        sit -= 1\n        ans += 1\n        s[i] = 'X'\n    i += 1\nprint(ans)\nprint(''.join(s))"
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
