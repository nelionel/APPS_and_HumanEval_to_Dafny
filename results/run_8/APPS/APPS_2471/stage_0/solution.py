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
        _SRC = "h, w, n = map(int,input().split())\n\nxy_pos = dict()\n\nfor i in range(n):\n    a, b = map(int, input().split())\n    for k in range(-2,1):\n        for l in range(-2,1):\n            x = (a-1) + k\n            y = (b-1) + l\n            if (0 <= x <=(h-1)-2) and (0 <= y <=(w-1)-2):\n                xy = str(x) + \"x\" + str(y)\n                if xy in xy_pos:\n                    xy_pos[xy] += 1\n                else:\n                    xy_pos[xy] = 1\n\nans = [0]*10                    \nfor v in xy_pos.values():\n    ans[v] += 1\nans[0] = (h-2)*(w-2) - sum(ans)\nfor i in range(10):\n    print(ans[i])"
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
