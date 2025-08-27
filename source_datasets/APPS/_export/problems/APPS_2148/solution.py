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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nn, r = map(int, input().split())\nxs = list(map(int, input().split()))\n\npoints = []\n\nfor x in xs:\n  y = r\n  for x0, y0 in points:\n    if abs(x - x0) <= 2 * r:\n      y = max(y, y0 + ((2*r)**2 - (x-x0)**2)**0.5)\n  points.append((x, y))\n\nprint(\" \".join(\"%.20f\" % p[1] for p in points))"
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
