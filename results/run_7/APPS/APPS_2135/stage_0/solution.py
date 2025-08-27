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
        _SRC = "h, w = list(map(int, input().split()))\nfield = [[c == \".\" for c in input()] + [False] for i in range(h)]\nfield.append([False] * (w + 1))\n\nsubVerts = [[0] * (w + 1) for i in range(h + 1)]\nsubHoriz = [[0] * (w + 1) for i in range(h + 1)]\n\nfor y in range(h):\n    subVerts[y][0] = 0\n    subHoriz[y][0] = 0\n\nfor x in range(w):\n    subHoriz[0][x] = 0\n    subVerts[0][x] = 0\n\nfor y in range(h):\n    for x in range(w):\n        subVerts[y + 1][x + 1] = subVerts[y + 1][x] + subVerts[y][x + 1] - subVerts[y][x]\n        if field[y][x] and field[y - 1][x]:\n            subVerts[y + 1][x + 1] += 1\n        \n        subHoriz[y + 1][x + 1] = subHoriz[y + 1][x] + subHoriz[y][x + 1] - subHoriz[y][x]\n        if field[y][x] and field[y][x - 1]:\n            subHoriz[y + 1][x + 1] += 1\n\n\n\nq = int(input())\nfor i in range(q):\n    y1, x1, y2, x2 = [int(x) - 1 for x in input().split()]\n    ansHoriz = subHoriz[y2 + 1][x2 + 1] - subHoriz[y1][x2 + 1] - subHoriz[y2 + 1][x1 + 1] + subHoriz[y1][x1 + 1]\n    ansVerts = subVerts[y2 + 1][x2 + 1] - subVerts[y1 + 1][x2 + 1] - subVerts[y2 + 1][x1] + subVerts[y1 + 1][x1]\n    print(ansHoriz + ansVerts)\n"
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
