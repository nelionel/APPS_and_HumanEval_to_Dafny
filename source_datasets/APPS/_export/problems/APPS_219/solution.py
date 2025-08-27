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
        _SRC = "n, m, s, d = list(map(int, input().split()))\n\nbeg = [float('-inf')]\nend = [float('-inf')]\n\na = [int(i) for i in input().split()]\n\nfor x in sorted(a):\n\tif (x - end[-1] > s + 1):\n\t\tbeg.append(x)\n\t\tend.append(x)\n\telse:\n\t\tend[-1] = x\n\nlast = 0\nR = []\nJ = []\n\nfor i in range(1, len(beg)):\n\tR.append(beg[i] - 1 - last)\n\tlast = (beg[i] - 1)\n\t\n\tJ.append(end[i] + 1 - last)\n\tlast = (end[i] + 1)\n\nok = True\nfor x in J:\n\tif (x > d):\n\t\tok = False\nfor x in R:\n\tif (x < s):\n\t\tok = False\n\n\nif ok:\n\tfor i in range(len(R)):\n\t\tprint('RUN', R[i])\n\t\tprint('JUMP', J[i])\n\tif (last < m):\n\t\tprint('RUN', m - last)\nelse:\n\tprint('IMPOSSIBLE')\n"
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
