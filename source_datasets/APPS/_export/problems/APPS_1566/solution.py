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
        _SRC = "N = int(input())\ngrid = []\nx1 = 50\ny1 = 50\nx2 = -1\ny2 = -1\nfor y in range(N):\n    grid.append(list(map(int, input())))\n    for x, num in enumerate(grid[-1]):\n        if num == 4:\n            x1 = min(x1, x)\n            y1 = min(y1, y)\n            x2 = max(x2, x)\n            y2 = max(y2, y)\n\nif x1 == 51:\n    print('No')\nelse:\n    for y in range(N):\n        for x in range(N):\n            ex = 0\n            if x1 <= x <= x2 and y1 <= y <= y2:\n                ex = 4\n            elif (x == x1-1 or x == x2+1) and y1 <= y <= y2:\n                ex = 2\n            elif (y == y1-1 or y == y2+1) and x1 <= x <= x2:\n                ex = 2\n            elif (x == x1-1 or x == x2+1) and (y == y1-1 or y == y2+1):\n                ex = 1\n            if ex != grid[y][x]:\n                print('No')\n                break\n        else:\n            continue\n        break\n    else:\n        print('Yes')\n"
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
