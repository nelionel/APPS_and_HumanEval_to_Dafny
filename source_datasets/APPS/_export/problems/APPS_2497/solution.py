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
        _SRC = "\nfrom itertools import combinations\n\nINF = float(\"inf\")\ndata = {d: [-INF, INF, -INF, INF] for d in 'RLUD'}\n\n_, *XYD = open(0).read().split()\nX = map(int, XYD[::3])\nY = map(int, XYD[1::3])\nD = map(data.get, XYD[2::3])\n\nfor x, y, d in zip(X, Y, D):\n    d[0] = max(d[0], x)\n    d[1] = min(d[1], x)\n    d[2] = max(d[2], y)\n    d[3] = min(d[3], y)\n\n\nX = [\n    (data[\"L\"][0], -1), (data[\"L\"][1], -1),\n    (data[\"R\"][0], 1), (data[\"R\"][1], 1),\n    (data[\"U\"][0], 0), (data[\"U\"][1], 0),\n    (data[\"D\"][0], 0), (data[\"D\"][1], 0),\n]\nY = [\n    (data[\"L\"][2], 0), (data[\"L\"][3], 0),\n    (data[\"R\"][2], 0), (data[\"R\"][3], 0),\n    (data[\"U\"][2], 1), (data[\"U\"][3], 1),\n    (data[\"D\"][2], -1), (data[\"D\"][3], -1),\n]\n\nX = [(x, dx) for x, dx in X if abs(x) < INF]\nY = [(y, dy) for y, dy in Y if abs(y) < INF]\n\nT = set(\n    [0] +\n    [max(0, (x - y) / (dy - dx)) for (x, dx), (y, dy) in combinations(X, 2) if dx != dy] +\n    [max(0, (x - y) / (dy - dx)) for (x, dx), (y, dy) in combinations(Y, 2) if dx != dy]\n)\n\n\ndef area(t):\n    XX = [t * dx + x for x, dx in X]\n    YY = [t * dy + y for y, dy in Y]\n\n    dx = max(XX) - min(XX)\n    dy = max(YY) - min(YY)\n\n    return dx * dy\n\n\nprint(min(map(area, T)))"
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
