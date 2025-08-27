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
        _SRC = "k = 0\nans = 0\nn = int(input())\na = input().split()\nfor i in range(2 * n):\n    s = float(a[i])\n    if s != int(s):\n        k+=1\n        ans += (int(s) + 1 - s)\n\nif ans - int(ans) > 0.5:\n    p = int(ans) + 1\nelse:\n    p = int(ans)\nif p > n:\n    p = n\nif (p + n >= k):\n    print('%.3f'% abs(ans - p))\nelse:\n    print('%.3f'% abs(ans - k + n))\n"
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
