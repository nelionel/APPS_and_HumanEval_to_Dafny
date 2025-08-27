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
        _SRC = "N = int( input() )\nA = list( map( int, input().split() ) )\n\nmaxa = max( A )\n\ndef upd( ftree, x, v ):\n  while x <= maxa:\n    ftree[ x ] = max( ftree[ x ], v )\n    x += x & -x\n\ndef qry( ftree, x ):\n  res = 0\n  while x:\n    res = max( res, ftree[ x ] )\n    x -= x & -x\n  return res\n\nst_len = [ 0 for i in range( N ) ]\nftree = [ 0 for i in range( maxa + 1 ) ]\nfor i in range( N - 1, -1, -1 ):\n  st_len[ i ] = qry( ftree, maxa + 1 - A[ i ] - 1 ) + 1\n  upd( ftree, maxa + 1 - A[ i ], st_len[ i ] )\n\ned_len = [ 0 for i in range( N ) ]\nftree = [ 0 for i in range( maxa + 1 ) ]\nfor i in range( N ):\n  ed_len[ i ] = qry( ftree, A[ i ] - 1 ) + 1\n  upd( ftree, A[ i ], ed_len[ i ] )\n\nmax_len = max( st_len )\nst_cnt_len = [ 0 for i in range( N + 1 ) ]\nfor i in range( N ):\n  if ed_len[ i ] + st_len[ i ] - 1 == max_len:\n    st_cnt_len[ st_len[ i ] ] += 1\n\nfor i in range( N ):\n  if ed_len[ i ] + st_len[ i ] - 1 != max_len:\n    print( 1, end = \"\" )\n  elif st_cnt_len[ st_len[ i ] ] > 1:\n    print( 2, end = \"\" )\n  else:\n    print( 3, end = \"\" )\nprint()\n"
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
