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
        _SRC = "n,m,k = [int(x) for x in input().split()]\n\nif k+2>n+m:\n    print(-1)\nelse:\n    if k >= n:\n        alpha = m // (k-n+2)\n    else:\n        alpha = m * (n // (k+1))\n    if k >= m:\n        beta = n // (k-m+2)\n    else:\n        beta = n * (m // (k + 1))\n    print(max(alpha, beta))\n"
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
