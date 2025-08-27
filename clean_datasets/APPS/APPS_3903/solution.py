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
        _SRC = "#!/usr/bin/env python3\n#\n# Three States\n#\nimport sys, os\nfrom collections import deque\nfrom pprint import pprint\n\ndef read_ints(): return list(map(int, input().split()))\ndef read_str(): return input().strip()\n\nn, m = read_ints()\ns = [read_str() for _ in range(n)]\n\nt = [set(), set(), set()]\n\nfor i in range(n):\n\tfor j in range(m):\n\t\tif s[i][j] in '123':\n\t\t\tfor ii, jj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:\n\t\t\t\tif 0 <= ii < n and 0 <= jj < m:\n\t\t\t\t\tif s[ii][jj] in '123.' and s[i][j] != s[ii][jj]:\n\t\t\t\t\t\tt[int(s[i][j]) - 1].add((i, j))\n\t\t\t\t\t\tbreak\n\nz = [[[1e18] * 3 for j in range(m)] for i in range(n)]\nans = 1e18\nfor root in range(3):\n\tq = deque()\n\tvi = [[False] * m for _ in range(n)]\n\tfor i, j in t[root]:\n\t\tq.append((i, j, 0))\n\t\tvi[i][j] = True\n\t\tz[i][j][root] = 0\n\tdist = [1e18] * 3\n\tdist[root] = 0\n\twhile q:\n\t\ti, j, d = q.popleft()\n\t\tfor ii, jj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:\n\t\t\tif 0 <= ii < n and 0 <= jj < m and not vi[ii][jj]:\n\t\t\t\tif s[ii][jj] == '.':\n\t\t\t\t\tvi[ii][jj] = True\n\t\t\t\t\tq.append((ii, jj, d + 1))\n\t\t\t\t\tz[ii][jj][root] = min(z[ii][jj][root], d + 1)\n\t\t\t\telif s[ii][jj] != s[i][j] and s[ii][jj] in '123':\n\t\t\t\t\tdist[int(s[ii][jj]) - 1] = min(dist[int(s[ii][jj]) - 1], d)\n\tans = min(ans, sum(dist))\n\nif ans >= 1e18:\n\tprint(-1)\nelse:\n\tfor i in range(n):\n\t\tfor j in range(m):\n\t\t\tif s[i][j] == '.':\n\t\t\t\tans = min(ans, sum(z[i][j]) - 2)\n\tprint(ans)\n"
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
