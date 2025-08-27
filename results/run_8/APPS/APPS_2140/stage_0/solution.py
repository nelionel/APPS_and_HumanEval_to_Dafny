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
        _SRC = "s = list(input())\nn = len(s) // 2\nm = int(input())\na = [int(x) for x in input().split()]\nsums = [0] * (n + 1)\nfor i in a:\n    sums[i - 1] += 1\nfor i in range(1, len(sums)):\n    sums[i] += sums[i-1]\n\nfor i in range(n):\n    if (sums[i] % 2 == 1):\n        s[i], s[-i-1] = s[-i-1], s[i]\n\nprint(\"\".join(s))\n\n"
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
