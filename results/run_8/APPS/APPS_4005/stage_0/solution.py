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
        _SRC = "x1, y1, x2, y2 = list(map( int, input().split() ))\nx3, y3, x4, y4 = list(map( int, input().split() ))\nx5, y5, x6, y6 = list(map( int, input().split() ))\n\ncovered = False\nif x3 <= x1 and y3 <= y1 and x4 >= x2 and y4 >= y2:\n    covered = True\nelif x5 <= x1 and y5 <= y1 and x6 >= x2 and y6 >= y2:\n    covered = True\nelif x1 >= x3 and x1 >= x5 and x2 <= x4 and x2 <= x6:\n    if min( y4, y6 ) >= max( y3, y5 ) and min( y3, y5 ) <= y1 and max( y4, y6 ) >= y2:\n        covered = True\nelif y1 >= y3 and y1 >= y5 and y2 <= y4 and y2 <= y6:\n    if min( x4, x6 ) >= max( x3, x5 ) and min( x3, x5 ) <= x1 and max( x4, x6 ) >= x2:\n        covered = True\n\nprint( \"NO\" if covered else \"YES\" )\n"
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
