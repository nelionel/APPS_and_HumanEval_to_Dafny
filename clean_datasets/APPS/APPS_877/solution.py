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
        _SRC = "import math\nimport sys\nfrom collections import Counter\n\ndef solve():\n    n, m = [int(x) for x in input().split()]\n    L, R = 1, n\n    for line in sys.stdin:\n        x, y = [int(x) for x in line.split()]\n        x, y = min(x, y), max(x, y)\n        L, R = max(L, x), min(R, y)\n        \n    return max(R - L, 0)\n\nprint(solve())\n\n"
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
