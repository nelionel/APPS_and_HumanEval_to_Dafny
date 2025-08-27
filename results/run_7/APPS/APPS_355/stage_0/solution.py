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
        _SRC = "grid = [list(input()) for i in range(8)]\nb = 9\nw = 9\ntblock = False\nbblock = False\nfor r in range(8):\n    for c in range(8):\n        for ri in range(r):\n            if grid[ri][c] == 'B':\n                tblock = True\n        for ri in range(r+1, 8):\n            if grid[ri][c] == 'W':\n                bblock = True\n        if grid[r][c] == 'B' and not bblock:\n            b = min([abs(7-r), b])\n        elif grid[r][c] == 'W' and not tblock:\n            w = min([w, r])\n        tblock = False\n        bblock = False\nif b < w:\n    print('B')\nelse:\n    print('A')\n        \n"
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
