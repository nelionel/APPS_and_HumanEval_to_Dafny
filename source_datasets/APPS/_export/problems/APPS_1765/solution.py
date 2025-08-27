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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\n\nmxa = max(a)\nv = 1 << 30\nwhile v > mxa:\n    v >>= 1\n\nwhile True:\n    d = -1\n    for i in range(n):\n        if a[i] & v:\n            d &= a[i]\n    if d % v == 0:\n        break\n    v >>= 1\n\nb = [i for i in a if i & v]\nprint(len(b))\nprint(' '.join(map(str,b)))\n"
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
