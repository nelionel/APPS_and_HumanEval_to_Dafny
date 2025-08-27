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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nc = 0\nl = 0\nb = 0\nwhile c < len(a) and a[c] == 0:\n    c += 1\n    b += 1\n\nif c == len(a):\n    print(0)\n    return\n\nd = len(a) - 1\nwhile a[d] != 1:\n    d -= 1\n    b += 1\n\nwhile c <= d:\n    if a[c] == 0:\n        l += 1\n    else:\n        if l > 1:\n            b += l\n        l = 0\n    c += 1\n\nprint(n - b)"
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
