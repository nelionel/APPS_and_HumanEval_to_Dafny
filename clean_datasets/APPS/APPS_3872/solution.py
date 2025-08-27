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
        _SRC = "def main():\n    a = list(input())\n    b = list(input())\n\n    n = len(a)\n    k = n\n    while k % 2 == 0:\n        k = k // 2\n\n    while k != n:\n        pairs = n // (k * 2)\n        for i in range(0, pairs * 2, 2):\n            if a[k * i:k * (i + 1)] > a[k * (i + 1):k * (i + 2)]:\n                a[k * i:k * (i + 1)], a[k * (i + 1):k * (i + 2)] = a[k * (i + 1):k * (i + 2)], a[k * i:k * (i + 1)]\n            if b[k * i:k * (i + 1)] > b[k * (i + 1):k * (i + 2)]:\n                b[k * i:k * (i + 1)], b[k * (i + 1):k * (i + 2)] = b[k * (i + 1):k * (i + 2)], b[k * i:k * (i + 1)]\n        k *= 2\n\n    if a == b:\n        print('YES')\n    else:\n        print('NO')\n\n\nmain()\n"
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
