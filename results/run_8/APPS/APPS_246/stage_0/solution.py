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
        _SRC = "def check(x, s):\n    k = 0\n    for i in str(x):\n        k += int(i)\n    return x - k >= s\n\n\nn, s = map(int, input().split())\nl = 0\nr = n\nwhile r - l > 1:\n    m = (l + r) // 2\n    if check(m, s):\n        r = m\n    else:\n        l = m\nif check(r, s):\n    print(n - r + 1)\nelse:\n    print(0)"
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
