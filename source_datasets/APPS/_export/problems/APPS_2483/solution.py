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
        _SRC = "n, C = map(int, input().split())\ntime = 0\nstc = []\nfor i in range(n):\n    temp = list(map(int, input().split()))\n    time = max(time, temp[1])\n    stc.append(temp)\ntv = [[0 for i in range(C)] for i in range(time + 1)]\nfor i in stc:\n    s, t, c = i[0], i[1], i[2]\n    for j in range(s, t + 1):\n        tv[j][c - 1] = 1\nans = 0\nfor i in tv:\n    ans = max(ans, sum(i))\nprint(ans)"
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
