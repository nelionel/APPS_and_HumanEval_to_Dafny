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
        _SRC = "a, k = input().split()\nk = int(k)\na = [i for i in a]\ni = 0\nwhile k > 0 and i < len(a):\n    m = a[i : i + k + 1].index(max(a[i : i + k + 1]))\n    if a[i + m] > a[i]:\n        k -= m\n        for j in range(i + m, i, -1):\n            a[j], a[j - 1] = a[j - 1], a[j]\n    i += 1\nprint(\"\".join(a))"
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
