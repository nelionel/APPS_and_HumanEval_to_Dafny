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
        _SRC = "import math\nn , d = list(map(int, input().split()))\n\nx = [list(map(int, input().split())) for _ in range(n)]\ncnt = 0\nsum_tmp = 0\n\nfor i in range(n):\n    for j in range(i+1, n):\n        for h in range(d):\n            sum_tmp += (x[i][h] - x[j][h]) ** 2\n        if math.sqrt(sum_tmp).is_integer():\n            cnt += 1\n        sum_tmp = 0\n\nprint(cnt)\n"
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
