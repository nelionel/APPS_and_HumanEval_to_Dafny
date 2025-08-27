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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\nCreated on Sat Sep 12 11:04:24 2020\n\n@author: liang\n\"\"\"\n\nW, H, x, y = map(int, input().split())\n\nans = [0] * 2\n\nans[0] = H*W/2\nif x == W/2 and y == H/2:\n    ans[1] = 1\nelse:\n    ans[1] = 0\nprint(\" \".join(map(str, ans)))"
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
