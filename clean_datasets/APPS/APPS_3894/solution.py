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
        _SRC = "def grundy(n, k):\n    if k % 2 == 0:\n        if n <= 2:\n            return n\n        else:\n            return n % 2 == 0\n    else:\n        if n <= 4:\n            return [0, 1, 0, 1, 2][n]\n        elif n % 2 == 1:\n            return 0\n        else:\n            return 2 if grundy(n // 2, k) == 1 else 1\n\n\ndef __starting_point():\n    n, k = list(map(int, input().split()))\n    xList = list(map(int, input().split()))\n    res = 0\n    for x in xList:\n        res ^= grundy(x, k)\n    print(\"Kevin\" if res else \"Nicky\")\n\n\n__starting_point()"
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
