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
        _SRC = "n, a, b, k = map(int, input().split())\nH = list(map(int, input().split()))\nfor i in range(n):\n    H[i] %= (a + b)\n    if H[i] == 0:\n        H[i] = a + b\nH.sort()\nans = 0\nfor x in H:\n    if x <= a:\n        ans += 1\n    else:\n        tok = (x + a - 1) // a - 1\n        if k >= tok:\n            k -= tok\n            ans += 1\nprint(ans)"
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
