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
        _SRC = "from bisect import *\nd = [{}, {}]\ni = [0, 0]\nfor q in range(int(input())):\n    a, t, x = map(int, input().split())\n    for k in [0, 1]:\n        d[k][x] = d[k].get(x, [])\n        i[k] = bisect(d[k][x], t)\n    if a < 3: d[-a][x].insert(i[-a], t)\n    else: print(i[1] - i[0])"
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
