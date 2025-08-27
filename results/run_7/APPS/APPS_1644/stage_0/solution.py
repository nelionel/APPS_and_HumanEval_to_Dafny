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
        _SRC = "from operator import attrgetter, itemgetter\nn = int(input());\narr = [[int(x) for x in input().split(' ')] for y in range(n)];\narr = sorted(arr, key=itemgetter(1,0,2), reverse=True);\ndp = [0 for x in range(n)];\ns = [];\nfor i in range(n):\n\twhile (s != [] and arr[s[-1]][0] >= arr[i][1]):\n\t\ts.pop();\n\tif (s != []):\n\t\tdp[i] = dp[s[-1]];\n\tdp[i] += arr[i][2];\n\ts.append(i);\nprint(max(dp));"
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
