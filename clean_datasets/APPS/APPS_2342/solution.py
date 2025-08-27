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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n    n, m = [int(x) for x in input().split()]\n    grid = [list(input()) for _ in range(n)]\n\n    has_good = any('G' in l for l in grid)\n\n    if not has_good:\n        print(\"Yes\")\n        continue\n\n    impossible = False\n    for i in range(n):\n        for j in range(m):\n            if grid[i][j] != 'B':\n                continue\n\n            for nbi, nbj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:\n                if 0 <= nbi < n and 0 <= nbj < m:\n                    if grid[nbi][nbj] == 'G':\n                        impossible = True\n                        break\n                    elif grid[nbi][nbj] == 'B' or grid[nbi][nbj] == '#':\n                        continue\n                    elif grid[nbi][nbj] == '.':\n                        grid[nbi][nbj] = \"#\"\n                    else:\n                        assert False, \"What's in the grid?\"\n\n    if grid[n-1][m-1] == '#' or impossible:\n        print(\"No\")\n        continue\n\n    seen = [[False]*m for _ in range(n)]\n    stack = [(n-1, m-1)]\n    seen[n-1][m-1] = True\n\n    while len(stack):\n        i, j = stack.pop()\n\n        for nbi, nbj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:\n            if 0 <= nbi < n and 0 <= nbj < m:\n                if grid[nbi][nbj] != '#' and not seen[nbi][nbj]:\n                    seen[nbi][nbj] = True\n                    stack.append((nbi, nbj))\n\n    for i in range(n):\n        for j in range(m):\n            if grid[i][j] == 'G' and not seen[i][j]:\n                impossible = True\n                break\n        if impossible:\n            break\n\n    if impossible:\n        print(\"No\")\n    else:\n        print(\"Yes\")\n"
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
