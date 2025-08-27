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
        _SRC = "n, t = map(int,input().split())\nwait = list(map(int,input().split()))\nseg = []\nfor i in range(n):\n    # to get the food in wait[i], wait __ seconds before running\n    m = max(0, wait[i]-i-1)\n    M = t-i-2\n    if m > M: continue\n    seg.append((m, -1))\n    seg.append((M, 1))\nseg.sort()\n\nans = 0\ncur = 0\nfor t, q in seg:\n    cur-= q\n    ans = max(ans, cur)\nprint(ans)"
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
