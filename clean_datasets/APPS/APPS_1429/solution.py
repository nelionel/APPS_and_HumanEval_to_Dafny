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
        _SRC = "n,s = input().split()\nn = int(n)\n\ncnt = {}\nat = 0\ngc = 0\nans = 0\ncnt[(0,0)] = 1\n\nfor si in s:\n    if si == \"A\":\n        at += 1\n    elif si==\"T\":\n        at -= 1\n    elif si==\"G\":\n        gc += 1\n    else:\n        gc -= 1\n    if (at,gc) in cnt:\n        ans += cnt[(at,gc)]\n        cnt[(at,gc)] += 1\n    else:\n        cnt[(at,gc)] = 1\nprint(ans)"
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
