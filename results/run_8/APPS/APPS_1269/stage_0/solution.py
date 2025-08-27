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
        _SRC = "n, m = map(int, input().split())\nl = list(map(int, input().split()))\nindex = [[0 for i in range(n)] for j in range(n)]\nfor i in range(n):\n\tmini = 10000000000000\n\tfor j in range(i, n):\n\t\tif l[j] < mini:\n\t\t\tinde = j\n\t\t\tmini = l[j]\n\t\tindex[i][j] = inde\nprime = 998244353\nd = {}\nval = [[1 for i in range(n + 1)] for j in range(n + 1)]\nfor i in range(n):\n\tfor j in range(n - i):\n\t\tif i == 0:\n\t\t\tval[j][j + i] = 1\n\t\telif i == 1:\n\t\t\tval[j][j + i] = 2\n\t\telse:\n\t\t\tind = index[j][j + i]\n\t\t\tsumap = 0\n\t\t\tsumak = 0\n\t\t\tfor p in range(j, ind +1):\n\t\t\t\tsumap += (val[j][p - 1] * val[p][ind - 1]) % prime\n\t\t\tfor k in range(ind, j + i + 1):\n\t\t\t\tsumak += (val[ind + 1][k] * val[k + 1][j + i]) % prime\n\t\t\tval[j][j + i] = (sumap * sumak) % prime\nprint(val[0][n-1])"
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
