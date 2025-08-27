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
        _SRC = "L=[]\nfor i in range(4):\n    L.append(input())\nans=\"NO\"\nfor i in range(3):\n    for j in range(3):\n        x=L[i][j]+L[i][j+1]+L[i+1][j]+L[i+1][j+1]\n        if(x.count('#')==3 or x.count('.')==3 or x.count('#')==4 or x.count('.')==4):\n            ans=\"YES\"\nprint(ans)\n            \n        \n"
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
