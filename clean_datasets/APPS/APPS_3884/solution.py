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
        _SRC = "from functools import reduce\nn=int(input())\nm=int(input())\na=input().split()\na=[int(x) for x in a]\nb=input().split()\nb=[int(x) for x in b]\nk=m\ny=1\nfor i in range(len(a)):\n    k=k*a[i]*b[i]\na=[int(x)-1 for x in a]\nb=[int(x)-1 for x in b]\nfor i in range(len(a)):\n    y=y*a[i]*b[i]\nif(y==0):\n    print(-1)\nelse:\n    print((k/y)-m)\n    \n"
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
