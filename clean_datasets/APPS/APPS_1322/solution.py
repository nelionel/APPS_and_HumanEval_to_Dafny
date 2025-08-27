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
        _SRC = "n = int(input())\nu, v, f, B = 1, 1 , 1, 10**9+7\nfor i in range(2,n+2):\n    u  = u * i % B\nfor i in range(2,n+n+3):\n    f  = f * i % B\ndef inv(u):\n    if u < 2:\n        return 1\n    return (-(B // u) * inv(B % u)) % B\n\nprint((f * inv(u) * inv(u) + B - 1) % B)\n    \n"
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
