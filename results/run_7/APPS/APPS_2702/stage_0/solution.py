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
        _SRC = "N=int(input())\nl=[]\nfor i in range (N):\n    a=input().split()\n    l.append(a)\ncount = 0\nfor i in range(N):\n    flag = 0\n    value=l[i].count('T')\n    for j in range (N):\n     if l[i][j] =='T' and i!=j :\n      if l[i] == l[j]:\n       continue\n      else:\n       flag=1\n       break\n    if flag==0 and count<value:\n     count=value\nprint(count)"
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
