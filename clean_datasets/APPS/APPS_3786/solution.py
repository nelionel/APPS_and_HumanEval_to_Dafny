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
        _SRC = "n = int(input())\np = [-1, 0] + [int(x) for x in input().split()]\nh = [0] * (n+1)\ncount = [0] * n\ncount[0] = 1\nmax_h = 0\nfor i in range(2, n+1):\n    h[i] = h[p[i]]+1\n    count[h[i]]+=1\n    max_h = max(max_h,h[i])\nans = 0\nfor i in range(max_h+1):\n    ans += count[i]%2\nprint(ans)"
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
