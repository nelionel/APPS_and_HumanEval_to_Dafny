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
        _SRC = "n = int(input())\na = list(map(int, input().split()))\nq = (10 ** 6) * [-1]\npnt = -1\nans = \"YES\"\nfor i in range(n):\n    if pnt == -1:\n        pnt += 1\n        q[pnt] = a[i]\n    else :\n        if q[pnt] == a[i] or abs(q[pnt] - a[i]) % 2 == 0:\n            q[pnt] = -1\n            pnt -= 1\n        else:\n            pnt += 1\n            q[pnt] = a[i]\nif pnt > 0 :\n    ans = \"NO\"\nprint(ans)\n        \n"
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
