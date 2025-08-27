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
        _SRC = "n = int(input())\nl = [ list(map(int,input().split())) for _ in range(4*n+1) ]\nx, y = list(map(list, list(zip(*l))))\nhx, lx, hy, ly = max(x), min(x), max(y), min(y)\ndef find(w, i):\n    for j in l:\n        if j[ w ] == i:\n            return j\n\nif x.count(hx) == 1:\n    print( *find( 0, hx ) )\nelif x.count(lx) == 1:\n    print( *find( 0, lx ) )\nelif y.count(hy) == 1:\n    print( *find( 1, hy ) )\nelif y.count(ly) == 1:\n    print( *find( 1, ly ) )\nelse:\n    for i in l:\n        if i[ 0 ] not in[ hx, lx ] and i[ 1 ] not in [ hy, ly ]:\n            print( *i )\n            break\n"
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
