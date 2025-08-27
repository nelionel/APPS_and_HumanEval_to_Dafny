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
        _SRC = "s, r = map(int, input().split())\nv = []\nfor i in range(s):\n\tv += [list(map(int, input().split()))]\nans = 0\np = [(0, 1), (0, -1), (1, 0), (-1, 0)]\nfor i in range(s):\n\tif v[i].count(1) == 0:\n\t\tcontinue\n\tif v[i].count(1) == 1:\n\t\tans += r - 1\n\telse: \n\t\ta = v[i].index(1)\n\t\tb = v[i][::-1].index(1)\n\t\tans += 2 * r - a - b - 2 * v[i].count(1)\nv1 = []\nfor i in range(r):\n\tv1 += [[v[j][i] for j in range(s)]]\nfor i in range(r):\n\tif v1[i].count(1) == 0:\n\t\tcontinue\n\tif v1[i].count(1) == 1:\n\t\tans += s - 1\n\telse: \n\t\ta = v1[i].index(1)\n\t\tb = v1[i][::-1].index(1)\n\t\tans += 2 * s - a - b - 2 * v1[i].count(1)\nprint(ans)"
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
