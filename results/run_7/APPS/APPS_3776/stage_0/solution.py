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
        _SRC = "n = int(input())\ns = input().split(':')\nif n == 12:\n    if s[0] == '00':\n        s[0] = '01'\n    elif int(s[0]) > 12 and s[0][1] == '0':\n        s[0] = '10'\n    elif int(s[0]) > 12:\n        s[0] = '0' + s[0][1]\nelse:\n    if int(s[0]) > 23:\n        s[0] = '0' + s[0][1]\nif int(s[1]) > 59:\n    s[1] = '0' + s[1][1]\nprint(':'.join(s))"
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
