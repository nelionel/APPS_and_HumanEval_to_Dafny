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
        _SRC = "n,k=map(int,input().split())\nL=list(map(int,input().split()))\nind=[]\nfor i in range(n):\n    if L[i]>n-k:ind.append(i)\nm=1\nfor i in range(len(ind)-1):\n    m*=(ind[i+1]-ind[i])\n    m%=998244353\nprint(((n*(n+1)//2)-((n-k)*((n-k)+1))//2),m)"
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
