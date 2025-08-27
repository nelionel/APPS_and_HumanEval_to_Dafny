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
        _SRC = "import sys\n\nn = int(sys.stdin.readline().strip())\nm = 0\nM = 0\n\nfor i in range (0, n):\n    line = sys.stdin.readline().strip().split()\n    s = line[0]\n    x = min([int(line[1]), int(line[2])])\n    y = max([int(line[1]), int(line[2])])\n    if s == '+':\n        m = max([m, x])\n        M = max([M, y])\n    else:\n        if x >= m and y >= M:\n            print(\"YES\")\n        else:\n            print(\"NO\")\n\n\n"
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
