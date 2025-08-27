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
        _SRC = "dhuang=0\na,b,c,d=list(map(int,input().split(' ')))\nhuang = [['*']*b for _ in range(a)]\nfor i in range(c):\n    x,y=list(map(int,input().split(' ')))\n    huang[x-1][y-1] = '#'\nfor i in range(a):\n    for j in range(b):\n        for k in range(i, a):\n            for l in range(j, b):\n                ct=0\n                for m in range(i, k+1):\n                    for n in range(j, l+1):\n                        if huang[m][n]=='#':\n                            ct+=1\n                if ct>=d:\n                    dhuang+=1\nprint(dhuang)\n"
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
