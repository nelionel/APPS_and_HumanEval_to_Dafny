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
        _SRC = "#!/usr/bin/env python3\n\ndef is_conn(i1, i2):\n  a, b = i1\n  c, d = i2\n  return (c < a < d or c < b < d)\n\nneighbors = {}\nintervals = []\n\nn = int(input())\nfor i in range(0, n):\n  q, x, y = [int(j) for j in input().split()]\n  if q == 1:\n    # we add to the interval\n    ourint = (x,y)\n    intervals.append(ourint)\n    neighbors[ourint] = []\n    # and check for edges\n    for interval in intervals:\n      # if they are connected, join them\n      if is_conn(interval, ourint):\n        neighbors[interval].append(ourint)\n      if is_conn(ourint, interval):\n        neighbors[ourint].append(interval)\n    \n  if q == 2:\n    # we check whether there is a path from x to y\n    # this is easy version, bfs should be enough\n    x -= 1\n    y -= 1\n    a = intervals[x]\n    b = intervals[y]\n    \n    visited = {a}\n    query = [a]\n    while len(query) > 0:\n        j = query[0]\n        query = query[1:]\n        for nei in neighbors[j]:\n            if not nei in visited:\n                query.append(nei)\n                visited = visited | {nei}\n\n    if b in visited:\n        print(\"YES\")\n    else:\n        print(\"NO\")     \n            \n              \n    \n"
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
