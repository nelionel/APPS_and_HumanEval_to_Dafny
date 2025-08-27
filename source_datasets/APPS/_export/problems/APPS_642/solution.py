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
        _SRC = "n,m=list(map(int,input().split()))\nif(m!=0):\n    L=list(map(int,input().split()))\nelse:\n    L=[]\n\nL.sort()\nvalid=True\nfor i in range(2,m):\n    if(L[i]-L[i-2]==2):\n        valid=False\nif(m==0 or(valid and L[0]!=1 and L[-1]!=n)):\n    print(\"YES\")\nelse:\n    print(\"NO\")\n"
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
