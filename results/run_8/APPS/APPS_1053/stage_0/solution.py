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
        _SRC = "a = [0]\ncur = 1\n\nwhile(cur < 10 ** 13):\n    x = a[-1]\n    a.append(x * 2 + cur)\n    cur *= 2\n\nn = int(input())\nn -= 1\n\nans = 0\ni = 1\ncur = 1\nwhile(n > 0):\n    x = n % 2\n    n = n // 2\n    if(x > 0):\n        ans += cur + a[i - 1]\n    i += 1\n    cur *= 2\n    \nprint(ans)"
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
