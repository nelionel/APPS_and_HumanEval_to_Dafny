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
        _SRC = "#!/usr/bin/env python\nn = int(input())\na = list(map(int, input().split()))\nk = [None, 4, 8, 15, 16, 23, 42]\ns = [n, 0, 0, 0, 0, 0, 0]\nfor ai in a:\n    for i in range(6, 0, -1):\n        if ai == k[i] and s[i - 1] > 0:\n            s[i] += 1; s[i - 1] -= 1\n            break\nprint(n - 6 * s[-1])\n"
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
