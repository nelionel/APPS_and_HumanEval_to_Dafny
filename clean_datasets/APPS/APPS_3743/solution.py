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
        _SRC = "n = int(input())\np = 2\nwhile n % p and p ** 2 <= n:\n    p += 1\nif p ** 2 > n:\n    p = n\npw = n.bit_length() // p.bit_length()\nwhile pow(p, pw) < n:\n    pw += 1\nwhile pow(p, pw) > n:\n    pw -= 1\nif pow(p, pw) == n:\n    print(p)\nelse:\n    print(1)\n"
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
