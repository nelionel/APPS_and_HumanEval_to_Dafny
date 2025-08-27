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
        _SRC = "import math\nfrom collections import deque\n\ndef main():\n\tn, m, k = list(map(int, input().split()))\n\tgrid = [\"\" for _ in range(n)]\n\tx, y = 0, 0\n\n\tfor i in range(n):\n\t\tgrid[i] = input()\n\t\tif 'X' in grid[i]:\n\t\t\tx, y = i, grid[i].index('X')\n\n\tif k % 2 == 1:\n\t\tprint(\"IMPOSSIBLE\")\n\t\treturn\n\n\tdx = [1, 0, 0, -1]\t\n\tdy = [0, -1, 1, 0]\n\tnames = {(x1, y1): sym for x1, y1, sym in zip(dx, dy, \"DLRU\")}\n\trev_names = {x1: y1 for x1, y1 in zip(\"DLRU\", \"URLD\")}\n\n\tdef ok(x, y):\n\t\treturn (0 <= x < n) and (0 <= y < m) and grid[x][y] != '*'\n\t\n\n\tdef bfs(x, y):\n\t\tMAX_DIST = (1 << 20)\n\t\tdist = [[MAX_DIST for y in range(m)] for x in range(n)]\n\t\tdist[x][y] = 0\n\t\tq = deque()\n\t\tq.append((x, y))\n\n\t\twhile len(q) > 0:\n\t\t\tx, y = q.popleft()\n\n\t\t\tfor x0, y0 in zip(dx, dy):\n\t\t\t\tif ok(x + x0, y + y0) and dist[x][y] + 1 < dist[x + x0][y + y0]:\n\t\t\t\t\tdist[x + x0][y + y0] = dist[x][y] + 1\n\t\t\t\t\tq.append((x + x0, y + y0))\t\t\n\n\t\treturn dist\t\t\t\n\n\tpath = []\n\tx_start, y_start = x, y\n\n\tdist = bfs(x_start, y_start)\n\n\tfor i in range(k // 2):\n\t\tfor x1, y1 in zip(dx, dy):\n\t\t\tif ok(x + x1, y + y1):\n\t\t\t\tpath.append(names.get((x1, y1)))\t\n\t\t\t\tx += x1\n\t\t\t\ty += y1\n\t\t\t\tbreak\n\t\telse:\n\t\t\tprint(\"IMPOSSIBLE\")\n\t\t\treturn\n\n\tmoves = k // 2\t\t\n\tfor i in range(k // 2):\n\t\tfor x1, y1 in zip(dx, dy):\n\t\t\tif ok(x + x1, y + y1) and dist[x + x1][y + y1] <= moves:\n\t\t\t\tpath.append(names.get((x1, y1)))\n\t\t\t\tx += x1\n\t\t\t\ty += y1\n\t\t\t\tmoves -= 1\n\t\t\t\tbreak\n\n\tprint(\"\".join(x for x in path))\n\ndef __starting_point():\n\tmain()\n__starting_point()"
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
