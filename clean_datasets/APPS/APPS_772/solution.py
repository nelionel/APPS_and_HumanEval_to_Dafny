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
        _SRC = "a = []\nb = []\nfor i in range(3):\n      t =  input().split() \n      a.append([int(t[0]), int(t[1]), int(t[2]) ] )\n      b.append([1, 1, 1])\n\ndef add(i, j, w):\n      if 2>=i>=0 and 2>=j>=0:\n            b[i][j] += w\n\nfor i in range(3):\n      for j in range(3):\n            add(i, j, a[i][j])\n            add(i-1, j, a[i][j])\n            add(i+1, j, a[i][j])\n            add(i, j+1, a[i][j])\n            add(i, j-1, a[i][j])\n\nfor i in range(3):\n      print( ''.join( map(str, [ [0,1][b[i][j]%2 ] for j in range(3) ] ) ) )\n"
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
