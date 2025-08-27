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
        _SRC = "n = int( input() )\nfor _ in range( n ):\n    s = input()\n    i = 0\n    a = set()\n    while i < len( s ):\n        if i == len( s ) - 1 or s[ i ] != s[ i + 1 ]:\n            a.add( s[ i ] )\n            i += 1\n        else:\n            i += 2\n    l = [ c for c in a ]\n    l.sort()\n    print( \"\".join( l ) )\n"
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
