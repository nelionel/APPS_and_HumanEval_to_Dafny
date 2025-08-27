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
        _SRC = "def read_data():\n    n, m = map(int, input().split())\n    maze = [[False] * (m + 2)]\n    for i in range(n):\n        maze.append([False] + [c == '.' for c in input().rstrip()] + [False])\n    maze.append([False] * (m + 2))\n    r1, c1 = map(int, input().split())\n    r2, c2 = map(int, input().split())\n    return n, m, maze, r1, c1, r2, c2\n\n\ndef solve(n, m, maze, r1, c1, r2, c2):\n    dots = count_surrounding_intact_ices(maze, r2, c2)\n    if maze[r2][c2] == False:\n        if r1 == r2 and c1 == c2:\n            return dots >= 1\n        else:\n            return solve_wfs(n, m, maze, r1, c1, r2, c2)\n    else:\n        if dots >= 2:\n            return solve_wfs(n, m, maze, r1, c1, r2, c2)\n        if dots == 0:\n            return False\n        if dots == 1:\n            return is_side_by_side(r1, c1, r2, c2)\n\n\ndef is_side_by_side(r1, c1, r2, c2):\n    if r1 == r2:\n        return abs(c1 - c2) == 1\n    if c1 == c2:\n        return abs(r1 - r2) == 1\n    return False\n\n\ndef count_surrounding_intact_ices(maze, r, c):\n    count = 0\n    for rr, cc in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]:\n        if maze[rr][cc]:\n            count += 1\n    return count\n\ndef solve_wfs(n, m, maze, r1, c1, r2, c2):\n    frontier = [(r1, c1)]\n    while frontier:\n        new_frontier = []\n        for r, c in frontier:\n            for nr, nc in [(r+1, c), (r-1, c), (r, c+1), (r, c-1)]:\n                if nr == r2 and nc == c2:\n                    return True\n                if not maze[nr][nc]:\n                    continue\n                maze[nr][nc] = False\n                new_frontier.append((nr, nc))\n        frontier = new_frontier\n    return False\n\ndef __starting_point():\n    n, m, maze, r1, c1, r2, c2 = read_data()\n    if solve(n, m, maze, r1, c1, r2, c2):\n        print('YES')\n    else:\n        print('NO')\n__starting_point()"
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
