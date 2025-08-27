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
        _SRC = "n = int(input())\np = [int(i) for i in input().split()]\ns = [0] * n\nfor i in range(1,n):\n    s[i] = s[i-1] ^ i\nq = 0\nfor i in range(n):\n    q = q ^ p[i]\n    if (n // (i+1)) % 2 == 1:\n        q = q ^ s[i]\n    q = q ^ s[n % (i+1)]\nprint(q)\n"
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
