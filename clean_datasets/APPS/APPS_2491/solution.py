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
        _SRC = "n, m = map( int, input().split() )\nedge_list = []\nfor _ in range( m ):\n    a_i, b_i, c_i = map( int, input().split() )\n    edge_list.append( ( a_i - 1, b_i - 1, - c_i ) )\n\nINF = float(\"inf\")\ncost = [ INF ] * n\ncost[ 0 ] = 0\n\nNegativeLoopExist = False\nfor i in range( n ):\n    for j in range( m ):\n        a, b, c = edge_list[ j ]\n        if cost[ a ] != INF and cost[ b ] > cost[ a ] + c:\n            cost[ b ] = cost[ a ] + c\n            if i == n - 1 and b == n - 1:\n                NegativeLoopExist = True\n\nif NegativeLoopExist:\n    print( \"inf\" )\nelse:\n    print( - cost[ n - 1 ] )"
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
