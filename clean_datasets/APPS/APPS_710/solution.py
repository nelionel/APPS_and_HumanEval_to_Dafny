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
        _SRC = "g = \"ACTG\"\n\ndef dist(a, b):\n    p = abs(ord(a) - ord(b))\n    return min(p, 26 - p)\n\ndef price(s):\n    return sum(dist(x, y) for x, y in zip(g, s))\n\nn = int(input())\ns = input()\nans = 100000\nfor i in range(len(s) - 3):\n    ans = min(ans, price(s[i:i+4]))\nprint(ans)\n"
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
