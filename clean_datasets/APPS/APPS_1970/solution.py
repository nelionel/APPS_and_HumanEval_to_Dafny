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
        _SRC = "def check(x, y):\n    return 0 <= x < 8 and 0 <= y < 8\n\ndef dfs1(x, y, T=0):\n    nonlocal first, used\n    if not(check(x, y)) or used[x][y]:\n        return\n    used[x][y] = True\n    first.add((x, y, T))\n    for pair in (2, 2), (2, -2), (-2, 2), (-2, -2):\n        dfs1(x + pair[0], y + pair[1], 1 - T)\n\ndef dfs2(x, y, T=0):\n    nonlocal second, used\n    if not(check(x, y)) or used[x][y]:\n        return\n    used[x][y] = True\n    second.add((x, y, T))\n    for pair in (2, 2), (2, -2), (-2, 2), (-2, -2):\n        dfs2(x + pair[0], y + pair[1], 1 - T)\n\n\nt = int(input())\nfor i in range(t):\n    if i > 0:\n        kuzma = input()\n    board = [input() for i in range(8)]\n    FoundFirst = False\n    for i in range(8):\n        for j in range(8):\n            if board[i][j] == 'K':\n                if not(FoundFirst):\n                    First = (i, j)\n                    FoundFirst = True\n                else:\n                    Second = (i, j)\n\n    used = [[0 for i in range(8)] for j in range(8)]\n    first = set()\n    dfs1(First[0], First[1])\n    used = [[0 for i in range(8)] for j in range(8)]\n    second = set()\n    dfs2(Second[0], Second[1])\n    intersection = first & second\n    IsOk = False\n    for x, y, t in intersection:\n        if board[x][y] != '#':\n            print(\"YES\")\n            IsOk = True\n            break\n    if not(IsOk):\n        print(\"NO\")\n    board = []\n"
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
