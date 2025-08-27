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
        _SRC = "from sys import *\nfrom collections import *\nfrom math import *\n\ninput = stdin.readline\n\ntc = int(input())\nfor tcase in range(tc):\n\tn, k = map(int, input().split())\n\tlo = 1\n\thi = 10 ** 19\n\tans = -1\n\twhile (lo <= hi):\n\t\tmid = (lo + hi) // 2\n\t\tdivi = mid - mid // n\n\t\tif (divi >= k):\n\t\t\tans = mid\n\t\t\thi = mid - 1\n\t\telse:\n\t\t\tlo = mid + 1\n\tprint(ans)"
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
