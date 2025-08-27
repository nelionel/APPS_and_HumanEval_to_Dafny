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
        _SRC = "n, m = map(int, input().split())\nif m < n - 1: print('-1')\nelif m == n - 1: print('0' + '10' * m)\nelif m == n: print('10' * m)\nelif m == n + 1: print('10' * n + '1')\nelse:\n    k = m - (n + 1)\n    if k > n + 1: print('-1')\n    elif k == n + 1: print('110' * n + '11')\n    else: print('110' * k + '10' * (n - k) + '1')"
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
