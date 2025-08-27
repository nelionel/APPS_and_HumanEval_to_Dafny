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
        _SRC = "import itertools\n\ndef valid(grid, path, perm, start, goal):\n    x, y = start\n    n = len(grid)\n    m = len(grid[0])\n    for move in path:\n        dx, dy = perm[int(move)]\n        x += dx\n        y += dy\n        if (x, y) == goal:\n            return True\n        if not (0 <= x < n and 0 <= y < m) or grid[x][y] == '#':\n            return False\n\n    return False\n\ndef main():\n    n, m = list(map(int, input().split()))\n    grid = [list(input()) for _ in range(n)]\n    for i in range(n):\n        for j in range(m):\n            if grid[i][j] == 'S':\n                sx, sy = i, j\n                grid[i][j] = '.'\n            elif grid[i][j] == 'E':\n                gx, gy = i, j\n                grid[i][j] = '.'\n\n\n    path = input()\n    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]\n    ans = 0\n    for perm in itertools.permutations(moves):\n        if valid(grid, path, perm, (sx, sy), (gx, gy)):\n            ans += 1\n\n    print(ans)\n\nmain()\n"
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
