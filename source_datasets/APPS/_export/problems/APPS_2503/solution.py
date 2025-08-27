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
        _SRC = "#!/usr/bin/env python3\n# coding=utf-8\n\nimport sys\n\nimport numpy as np\n\nn, k = list(map(int, sys.stdin.readline().strip().split(\" \")))\nxyc = [l.strip().split(\" \") for l in sys.stdin.readlines()]\nxy = [(int(_x) % (2 * k), int(_y) % (2 * k) if _c == \"W\" else (int(_y) + k) % (2 * k))\n      for (_x, _y, _c) in xyc]\n\n# ans = np.zeros((2 * k, 2 * k), dtype=np.int32)\nans = [[0 for j in range(2 * k + 1)] for i in range(2 * k + 1)]\nfor _x, _y in xy:\n    if (_x - k + 0.5) * (_y - k + 0.5) > 0:\n        _x %= k\n        _y %= k\n        ans[_x][_y] += 2\n        ans[_x + k][_y] -= 2\n        ans[_x][_y + k] -= 2\n        ans[_x + k][_y + k] += 2\n        ans[_x + k][0] += 1\n        ans[0][_y + k] += 1\n        ans[0][0] += 1\n        ans[_x][0] -= 1\n        ans[0][_y] -= 1\n    else:\n        _x %= k\n        _y %= k\n        ans[_x][_y] -= 2\n        ans[_x + k][_y] += 2\n        ans[_x][_y + k] += 2\n        ans[_x + k][_y + k] -= 2\n        ans[_x + k][0] -= 1\n        ans[0][_y + k] -= 1\n        ans[_x][0] += 1\n        ans[0][_y] += 1\nprint((np.asarray(ans).cumsum(axis=1).cumsum(axis=0).max()))\n"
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
