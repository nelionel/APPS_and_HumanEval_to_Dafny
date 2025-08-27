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
        _SRC = "import math\nn, x1, y1, x2, y2 = [int(x) for x in input().split()]\npoints = []\nfor i in range(n):\n    points.append(tuple(int(x) for x in input().split()))\nd = lambda p1, p2: (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2\nfirst = (x1, y1)\nsecond = (x2, y2)\ndistances = [(d(first, point), d(second, point)) for point in points]\ndistances.sort()\nmaxtaild = [0 for i in range(n+1)]\nfor i in range(n-1, -1, -1):\n    maxtaild[i] = max(maxtaild[i+1], distances[i][1])\nprint(min(maxtaild[0], min(distances[i][0] + maxtaild[i+1] for i in range(n))))\n"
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
